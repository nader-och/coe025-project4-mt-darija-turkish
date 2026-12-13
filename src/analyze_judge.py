"""Unblind the judge after all three rounds are recorded and summarize.

Decision rule per item:
  - Rounds 1 and 2 must pick the same candidate (after mapping positions
    back to c1/c2). If they do not, the judge showed position bias on that
    item and the item goes to bilingual review.
  - Round 3 (reference shown) is compared with that blind decision. Any
    change, or a reported reference conflict, is flagged for bilingual review.

Usage:
    python src/analyze_judge.py
"""

import csv
import json
import random
import sys

import config as C
from common import read_jsonl
from judge import JUDGE_DIR, PRIVATE_DIR

N_BOOT = 2000


def load_rounds(direction):
    rounds = {}
    for rnd in (1, 2, 3):
        path = JUDGE_DIR / f"test_{direction}_round{rnd}.jsonl"
        if not path.exists():
            return None
        rounds[rnd] = {r["item_id"]: r for r in read_jsonl(path)}
    return rounds


def bootstrap_ci(scores, seed=C.SEED):
    rng = random.Random(seed)
    n = len(scores)
    means = sorted(sum(rng.choice(scores) for _ in range(n)) / n for _ in range(N_BOOT))
    return means[int(0.025 * N_BOOT)], means[int(0.975 * N_BOOT) - 1]


def no_conflict(value):
    text = str(value).strip().lower() if value is not None else ""
    return text in {"", "no", "null"} or text.startswith("none")


def analyze(direction):
    rounds = load_rounds(direction)
    frozen = sorted(read_jsonl(C.DATA_DIR / "test_frozen.jsonl"), key=lambda r: r["order"])
    ids = [r["item_id"] for r in frozen if r["in_judge"]]
    if rounds is None or any(i not in rounds[k] for k in rounds for i in ids):
        print(f"{direction}: not every judgment is recorded yet; the mapping stays hidden.")
        return None

    mapping = json.loads((PRIVATE_DIR / f"mapping_test_{direction}.json").read_text(encoding="utf-8"))
    direct = {r["item_id"]: r for r in read_jsonl(C.OUT_DIR / f"{direction}_direct.jsonl")}
    pivot = {r["item_id"]: r for r in read_jsonl(C.OUT_DIR / f"{direction}_pivot.jsonl")}

    def system(cand, item_id):
        return mapping[item_id][cand] if cand in ("c1", "c2") else cand

    rows, flagged = [], []
    for i in ids:
        r1, r2, r3 = (rounds[k][i] for k in (1, 2, 3))
        v1, v2, v3 = r1["verdict_candidate"], r2["verdict_candidate"], r3["verdict_candidate"]
        consistent = v1 == v2
        blind = v1 if consistent else "review"
        ref_conflict = not no_conflict(r3.get("reference_conflict"))
        r3_changed = v3 != blind
        row = {
            "item_id": i,
            "round1": system(v1, i), "round2": system(v2, i), "round3": system(v3, i),
            "position_consistent": consistent,
            "same_position_twice": (not consistent and r1["verdict_position"] in ("A", "B")
                                    and r1["verdict_position"] == r2["verdict_position"]),
            "blind_decision": system(blind, i),
            "round3_changed": r3_changed,
            "reference_conflict": r3.get("reference_conflict") if ref_conflict else "",
            "needs_bilingual_review": blind == "review" or r3_changed or ref_conflict,
        }
        rows.append(row)
        if row["needs_bilingual_review"]:
            flagged.append({
                **row,
                "source": direct[i]["source"],
                "english_pivot": pivot[i].get("english_pivot", ""),
                "direct_output": direct[i]["hypothesis"],
                "pivot_output": pivot[i]["hypothesis"],
                "reference": direct[i]["reference"],
                "judge_reason_round1": r1.get("reason"),
                "judge_reason_round3": r3.get("reason"),
            })

    write_csv(C.RESULTS_DIR / f"judge_items_{direction}.csv", rows)
    write_csv(C.REVIEW_DIR / f"needs_review_{direction}.csv", flagged)

    n = len(rows)
    count = lambda key, val: sum(r[key] == val for r in rows)
    scores = [1 if r["blind_decision"] == "direct" else -1 if r["blind_decision"] == "pivot" else 0
              for r in rows]
    lo, hi = bootstrap_ci(scores)
    return {
        "direction": direction, "n": n,
        "direct": count("blind_decision", "direct"),
        "pivot": count("blind_decision", "pivot"),
        "tie": count("blind_decision", "tie"),
        "review": count("blind_decision", "review"),
        "consistent": sum(r["position_consistent"] for r in rows),
        "same_position_twice": sum(r["same_position_twice"] for r in rows),
        "round3_changed": sum(r["round3_changed"] for r in rows),
        "reference_conflicts": sum(bool(r["reference_conflict"]) for r in rows),
        "flagged": len(flagged),
        "net": sum(scores) / n, "ci": (lo, hi),
    }


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        if not rows:
            f.write("")
            return
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def main():
    summaries = [s for d in C.DIRECTIONS if (s := analyze(d))]
    if not summaries:
        sys.exit("nothing to summarize")
    lines = [
        "| Direction | Items | Direct wins | Pivot wins | Tie | Review | Position-consistent (R1 = R2) | R3 changed | Reference conflicts | Sent to bilingual review | Net (direct − pivot) [95% CI] |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for s in summaries:
        src, tgt = C.DIRECTIONS[s["direction"]]
        lines.append(
            f"| {src} → {tgt} | {s['n']} | {s['direct']} | {s['pivot']} | {s['tie']} | {s['review']} | "
            f"{s['consistent']}/{s['n']} ({s['same_position_twice']} chose the same position twice) | "
            f"{s['round3_changed']} | {s['reference_conflicts']} | {s['flagged']} | "
            f"{s['net']:+.2f} [{s['ci'][0]:+.2f}, {s['ci'][1]:+.2f}] |")
    text = "\n".join(lines) + (
        "\n\nNet = (direct wins − pivot wins) / items; ties and reviews count 0. "
        f"95% CI from {N_BOOT} paired bootstrap resamples of item IDs.\n")
    (C.RESULTS_DIR / "judge_summary.md").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
