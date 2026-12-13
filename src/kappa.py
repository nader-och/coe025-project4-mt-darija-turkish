"""Calibrate the judge: Cohen's kappa between the bilingual reviewers'
final_choice and the judge's blind decision, separately for each direction.

Also reports the agreement between the two reviewers (human vs human),
how often the judge abstains (review) and its accuracy where it decides.

Usage (after the reviewers filled the calibration sheets and the judge
finished all three rounds):
    python src/kappa.py
"""

import csv

from sklearn.metrics import cohen_kappa_score

import config as C
from common import read_jsonl
from judge import JUDGE_DIR

LABELS = ["c1", "c2", "tie", "review"]


def norm(x):
    x = (x or "").strip().lower()
    return {"1": "c1", "2": "c2", "a": "c1", "b": "c2"}.get(x, x)


def judge_blind(direction):
    """Blind judge decision in c1/c2 terms: rounds 1 and 2 must agree."""
    r1 = {r["item_id"]: r["verdict_candidate"] for r in read_jsonl(JUDGE_DIR / f"test_{direction}_round1.jsonl")}
    r2 = {r["item_id"]: r["verdict_candidate"] for r in read_jsonl(JUDGE_DIR / f"test_{direction}_round2.jsonl")}
    return {i: (r1[i] if r1[i] == r2.get(i) else "review") for i in r1}


def kappa(a, b):
    if len(set(a) | set(b)) < 2:
        return float("nan")
    return cohen_kappa_score(a, b, labels=LABELS)


def fmt(x):
    return "— (one reviewer)" if x != x else f"{x:.2f}"


def main():
    lines = ["| Direction | Items | κ judge vs reviewers | κ Nader vs Bashir | Judge coverage (decided) | Agrees / decided | Correct / all |",
             "|---|---|---|---|---|---|---|"]
    disagreements, notes = [], []
    for direction in C.DIRECTIONS:
        sheet = C.REVIEW_DIR / f"calibration_sheet_{direction}.csv"
        if not sheet.exists():
            print(f"skip {direction}: no calibration sheet")
            continue
        with open(sheet, encoding="utf-8-sig") as f:
            rows = [r for r in csv.DictReader(f) if norm(r["final_choice"]) in LABELS]
        if not rows:
            print(f"skip {direction}: final_choice is empty")
            continue
        judge = judge_blind(direction)
        rows = [r for r in rows if r["item_id"] in judge]
        reviewers = sorted({r.get("reviewer", "") for r in rows if r.get("reviewer")})
        gold = [norm(r["final_choice"]) for r in rows]
        pred = [judge[r["item_id"]] for r in rows]

        both = [(norm(r["nader_choice"]), norm(r["bashir_choice"])) for r in rows
                if norm(r["nader_choice"]) in LABELS and norm(r["bashir_choice"]) in LABELS]
        k_hh = kappa([a for a, _ in both], [b for _, b in both]) if both else float("nan")

        decided = [(g, p) for g, p in zip(gold, pred) if p != "review"]
        agree = sum(g == p for g, p in decided)
        n = len(rows)
        src, tgt = C.DIRECTIONS[direction]
        lines.append(
            f"| {src} → {tgt} | {n} | {kappa(gold, pred):.2f} | {fmt(k_hh)} | "
            f"{len(decided)}/{n} = {len(decided) / n:.0%} | "
            f"{agree}/{len(decided)} = {agree / max(len(decided), 1):.0%} | "
            f"{agree}/{n} = {agree / n:.0%} |")
        notes.append(f"{src} → {tgt}: reviewed by " + "; ".join(reviewers))
        for r, g, p in zip(rows, gold, pred):
            if g != p:
                disagreements.append({"direction": direction, "item_id": r["item_id"],
                                      "reviewers": g, "judge": p, "reason": r.get("reason", "")})

    text = "\n".join(lines) + "\n\n" + "\n".join(f"- {x}" for x in notes) + "\n\nLabels: c1, c2, tie, review (review = abstention). " \
           "Read every disagreement below before trusting the judge.\n"
    if disagreements:
        text += "\n| Direction | Item | Reviewers | Judge | Reviewers' reason |\n|---|---|---|---|---|\n"
        text += "\n".join(f"| {d['direction']} | {d['item_id']} | {d['reviewers']} | {d['judge']} | {d['reason']} |"
                          for d in disagreements) + "\n"
    (C.RESULTS_DIR / "calibration_kappa.md").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
