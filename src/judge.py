"""LLM-as-a-judge in three rounds, comparing the direct and pivot outputs.

Each candidate gets a neutral ID (c1 or c2) chosen at random per item. The
mapping from c1/c2 to direct/pivot is written to judge_private/ and is not
read again until every judgment is recorded (see analyze_judge.py).

Round 1: system names hidden, source shown, A = c1, B = c2, no reference.
Round 2: a fresh request with the positions swapped (A = c2, B = c1).
Round 3: the reference is revealed and the judge decides again (A = c1, B = c2).

Every request is a new API call with no earlier messages (a fresh session).
The judge answers A, B, tie or review (low confidence: a human must check).

Usage:
    export ANTHROPIC_API_KEY=...        (your own key; never commit it)
    python src/judge.py --direction ary-tur --dry_run    # see the prompt and cost
    python src/judge.py --direction ary-tur              # rounds 1-3
"""

import argparse
import json
import os
import random
import re
import sys
import time

import config as C
from common import now_utc, read_jsonl, write_jsonl

PRIVATE_DIR = C.ROOT / "judge_private"
JUDGE_DIR = C.ROOT / "judge"

LANG_NAMES = {
    C.DARIJA: "Moroccan Arabic (Darija), written in Arabic script",
    C.TURKISH: "Turkish",
}

# USD per million tokens (input, output). Update if the price list changes.
PRICES = {"claude-sonnet-5-5": (2.0, 10.0), "claude-haiku-5-5": (0.10, 0.50),
          "claude-opus-5-5": (4.0, 20.0)}

PROMPT = """You are a careful bilingual translation reviewer.
Source language: {src_name}. Target language: {tgt_name}.

Compare two candidate translations of the SOURCE. Judge only meaning fidelity
to the source and whether the output is really in {tgt_name}. Ignore which
candidate comes first.

Steps:
1. List the key facts of the SOURCE: participants, actions, numbers, dates,
   names, negation, and who does what to whom. Quote the source span for each.
2. For each candidate, list errors: a fact changed, dropped or added, a wrong
   name or number, reversed roles, lost negation, wrong output language.
   Quote the candidate span. Mark each error "critical" or "minor".
3. Decide:
   - "A" or "B" if one candidate preserves the source meaning better;
   - "tie" if both preserve the same supported meaning equally well;
   - "review" if you cannot read the source with confidence, the source is
     ambiguous without more context, or you are not sure.
{reference_block}
SOURCE:
{source}

CANDIDATE A:
{cand_a}

CANDIDATE B:
{cand_b}

Answer with one JSON object only, no other text:
{{"source_facts": [{{"fact": "...", "source_span": "..."}}],
  "errors_A": [{{"span": "...", "type": "...", "severity": "critical|minor"}}],
  "errors_B": [{{"span": "...", "type": "...", "severity": "critical|minor"}}],
{reference_field}  "verdict": "A|B|tie|review",
  "reason": "one or two sentences"}}"""

REFERENCE_BLOCK = """
A human REFERENCE translation is also given. It can be incomplete or wrong:
check it against the source. Use it as extra evidence, not as the answer.
If the reference conflicts with the source, say so in "reference_conflict".

REFERENCE:
{reference}
"""
REFERENCE_FIELD = '  "reference_conflict": "none or a short description",\n'

ROUNDS = {
    1: {"order": ("c1", "c2"), "reference": False},
    2: {"order": ("c2", "c1"), "reference": False},
    3: {"order": ("c1", "c2"), "reference": True},
}


def build_items(direction, which):
    """Join the two routes and assign neutral candidate IDs (hidden mapping)."""
    sub = "" if which == "test" else "tuning/"
    direct = {r["item_id"]: r for r in read_jsonl(C.OUT_DIR / f"{sub}{direction}_direct.jsonl")}
    pivot = {r["item_id"]: r for r in read_jsonl(C.OUT_DIR / f"{sub}{direction}_pivot.jsonl")}
    if which == "test":
        frozen = sorted(read_jsonl(C.DATA_DIR / "test_frozen.jsonl"), key=lambda r: r["order"])
        ids = [r["item_id"] for r in frozen if r["in_judge"]]
    else:
        ids = sorted(direct)

    mapping_path = PRIVATE_DIR / f"mapping_{which}_{direction}.json"
    if mapping_path.exists():
        mapping = json.loads(mapping_path.read_text(encoding="utf-8"))
    else:
        rng = random.Random(f"{C.SEED}-{direction}-{which}")
        mapping = {}
        for i in ids:
            systems = ["direct", "pivot"]
            rng.shuffle(systems)
            mapping[i] = {"c1": systems[0], "c2": systems[1]}
        PRIVATE_DIR.mkdir(exist_ok=True)
        mapping_path.write_text(json.dumps(mapping, indent=1), encoding="utf-8")

    by_route = {"direct": direct, "pivot": pivot}
    items = []
    for i in ids:
        m = mapping[i]
        items.append({
            "item_id": i,
            "source": direct[i]["source"],
            "reference": direct[i]["reference"],
            "c1": by_route[m["c1"]][i]["hypothesis"],
            "c2": by_route[m["c2"]][i]["hypothesis"],
        })
    return items


def make_prompt(item, direction, rnd):
    src, tgt = C.DIRECTIONS[direction]
    first, second = ROUNDS[rnd]["order"]
    with_ref = ROUNDS[rnd]["reference"]
    return PROMPT.format(
        src_name=LANG_NAMES[src], tgt_name=LANG_NAMES[tgt],
        reference_block=REFERENCE_BLOCK.format(reference=item["reference"]) if with_ref else "",
        reference_field=REFERENCE_FIELD if with_ref else "",
        source=item["source"], cand_a=item[first], cand_b=item[second],
    )


def parse_verdict(text):
    match = re.search(r"\{.*\}", text, re.S)
    if not match:
        return None, "review"
    try:
        obj = json.loads(match.group(0))
    except json.JSONDecodeError:
        return None, "review"
    verdict = str(obj.get("verdict", "review")).strip()
    verdict = {"a": "A", "b": "B"}.get(verdict.lower(), verdict.lower())
    if verdict not in {"A", "B", "tie", "review"}:
        verdict = "review"
    return obj, verdict


def to_candidate(verdict, rnd):
    """Map a position verdict (A/B) back to the persistent candidate ID."""
    first, second = ROUNDS[rnd]["order"]
    return {"A": first, "B": second}.get(verdict, verdict)


class ClaudeJudge:
    def __init__(self, model):
        import anthropic
        if not os.environ.get("ANTHROPIC_API_KEY"):
            sys.exit("Set ANTHROPIC_API_KEY in your terminal first.")
        self.client = anthropic.Anthropic()
        self.model = model

    def __call__(self, prompt):
        for attempt in range(5):
            try:
                msg = self.client.messages.create(
                    model=self.model, max_tokens=C.JUDGE_MAX_TOKENS,
                    temperature=C.JUDGE_TEMPERATURE,
                    messages=[{"role": "user", "content": prompt}],
                )
                text = "".join(b.text for b in msg.content if b.type == "text")
                return text, msg.usage.input_tokens, msg.usage.output_tokens
            except Exception as err:  # rate limits, network errors
                wait = 2 ** attempt * 5
                print(f"  API error ({err.__class__.__name__}); retry in {wait}s")
                time.sleep(wait)
        raise RuntimeError("judge API failed 5 times")


def cost(model, tok_in, tok_out):
    p_in, p_out = PRICES.get(model, (0, 0))
    return tok_in / 1e6 * p_in + tok_out / 1e6 * p_out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--direction", choices=list(C.DIRECTIONS), required=True)
    ap.add_argument("--set", dest="which", choices=["test", "tuning"], default="test")
    ap.add_argument("--rounds", default="1,2,3")
    ap.add_argument("--model", default=C.JUDGE_MODEL)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--dry_run", action="store_true",
                    help="print the first prompt and a cost estimate; no API calls")
    args = ap.parse_args()

    items = build_items(args.direction, args.which)[: args.limit]
    rounds = [int(r) for r in args.rounds.split(",")]

    if args.dry_run:
        print(make_prompt(items[0], args.direction, 1))
        est_in = sum(len(make_prompt(it, args.direction, r)) for it in items for r in rounds) / 2.5
        est_out = 450 * len(items) * len(rounds)
        print(f"\n{len(items)} items x {len(rounds)} rounds = {len(items) * len(rounds)} calls")
        print(f"rough estimate: {est_in:,.0f} input + {est_out:,.0f} output tokens "
              f"= about ${cost(args.model, est_in, est_out):.2f} with {args.model}")
        return

    judge = ClaudeJudge(args.model)
    total_in = total_out = 0
    for rnd in rounds:
        out_path = JUDGE_DIR / f"{args.which}_{args.direction}_round{rnd}.jsonl"
        done = {r["item_id"]: r for r in read_jsonl(out_path)} if out_path.exists() else {}
        rows = list(done.values())
        for k, item in enumerate(items):
            if item["item_id"] in done:
                continue
            if item["c1"].strip() == item["c2"].strip():
                # identical outputs: nothing to compare, no API call
                obj, verdict = {"reason": "identical outputs", "reference_conflict": None}, "tie"
            else:
                prompt = make_prompt(item, args.direction, rnd)
                text, t_in, t_out = judge(prompt)
                total_in, total_out = total_in + t_in, total_out + t_out
                obj, verdict = parse_verdict(text)
            rows.append({
                "item_id": item["item_id"], "round": rnd, "judge": args.model,
                "position_A": ROUNDS[rnd]["order"][0],
                "verdict_position": verdict,
                "verdict_candidate": to_candidate(verdict, rnd),
                "reference_conflict": (obj or {}).get("reference_conflict"),
                "reason": (obj or {}).get("reason"),
                "raw": obj if obj is not None else text,
                "date": now_utc(),
            })
            write_jsonl(out_path, rows)   # save after every call, so a crash loses nothing
            print(f"round {rnd} [{k + 1}/{len(items)}] {item['item_id']}: {verdict}")
        print(f"round {rnd} done -> {out_path.name}")
    print(f"tokens: {total_in:,} in, {total_out:,} out; "
          f"cost about ${cost(args.model, total_in, total_out):.2f}")


if __name__ == "__main__":
    main()
