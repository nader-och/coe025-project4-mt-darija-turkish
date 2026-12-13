"""Import judge answers produced in separate fresh Claude sessions.

Alternative to judge.py when no API key is used: each (direction, round,
batch of 25 items) was judged in its own fresh session from the same prompts
that judge.py builds (make_prompt). Each session wrote JSON Lines with
item_id, verdict (A/B/tie/review), reference_conflict and reason.

This script converts them to judge/test_<direction>_round<k>.jsonl, the same
format judge.py writes, so analyze_judge.py and kappa.py work unchanged.

Usage:
    python src/import_judge_sessions.py --in_dir judge_sessions
"""

import argparse
import json
import sys
from pathlib import Path

import config as C
from common import now_utc, read_jsonl, write_jsonl
from judge import JUDGE_DIR, ROUNDS, build_items, parse_verdict, to_candidate

JUDGE_NAME = "claude-opus-5-5 (fresh session per round and batch)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in_dir", required=True)
    args = ap.parse_args()
    in_dir = Path(args.in_dir)

    for direction in C.DIRECTIONS:
        items = build_items(direction, "test")
        identical = {it["item_id"] for it in items if it["c1"].strip() == it["c2"].strip()}
        for rnd in ROUNDS:
            answers = {}
            for path in sorted(in_dir.glob(f"{direction}_r{rnd}_b*.jsonl")):
                for row in read_jsonl(path):
                    answers[row["item_id"]] = row
            rows, missing = [], []
            for it in items:
                i = it["item_id"]
                if i in identical:
                    obj, verdict = {"reason": "identical outputs", "reference_conflict": None}, "tie"
                elif i in answers:
                    obj, verdict = parse_verdict(json.dumps(answers[i], ensure_ascii=False))
                else:
                    missing.append(i)
                    continue
                rows.append({
                    "item_id": i, "round": rnd, "judge": JUDGE_NAME,
                    "position_A": ROUNDS[rnd]["order"][0],
                    "verdict_position": verdict,
                    "verdict_candidate": to_candidate(verdict, rnd),
                    "reference_conflict": (obj or {}).get("reference_conflict") if rnd == 3 else None,
                    "reason": (obj or {}).get("reason"),
                    "raw": obj,
                    "date": now_utc(),
                })
            if missing:
                sys.exit(f"{direction} round {rnd}: {len(missing)} items missing, e.g. {missing[:3]}")
            write_jsonl(JUDGE_DIR / f"test_{direction}_round{rnd}.jsonl", rows)
            print(f"{direction} round {rnd}: {len(rows)} judgments")


if __name__ == "__main__":
    main()
