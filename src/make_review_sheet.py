"""Make the blind sheet for the bilingual reviewers (calibration set).

The sheet shows the source and the two candidates under their neutral IDs
(c1, c2). It never shows the judge's answers or which system made which
candidate. Fill it in BEFORE looking at any judge result.

Reviewers:
  - Nader reads Darija: he writes the meaning of the Darija side.
  - Bashir reads Arabic and Turkish: he checks the Turkish side.
  Each writes his own choice first (c1, c2, tie or review), then the two
  agree on final_choice and write the reason.

Usage:
    python src/make_review_sheet.py
Open the CSV in Excel or Google Sheets (UTF-8).
"""

import csv

import config as C
from common import read_jsonl
from judge import build_items

COLUMNS = ["item_id", "source", "darija_meaning", "candidate_c1", "candidate_c2",
           "nader_choice", "bashir_choice", "final_choice", "reason",
           "reference_look_after_deciding"]


def main():
    frozen = sorted(read_jsonl(C.DATA_DIR / "test_frozen.jsonl"), key=lambda r: r["order"])
    calib = {r["item_id"] for r in frozen if r["in_calibration"]}
    C.REVIEW_DIR.mkdir(exist_ok=True)
    for direction in C.DIRECTIONS:
        try:
            items = [it for it in build_items(direction, "test") if it["item_id"] in calib]
        except FileNotFoundError:
            print(f"skip {direction}: translate both routes first")
            continue
        path = C.REVIEW_DIR / f"calibration_sheet_{direction}.csv"
        if path.exists():
            print(f"{path.name} exists; not overwriting reviewer work")
            continue
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=COLUMNS)
            w.writeheader()
            for it in items:
                w.writerow({"item_id": it["item_id"], "source": it["source"],
                            "candidate_c1": it["c1"], "candidate_c2": it["c2"],
                            "reference_look_after_deciding": it["reference"]})
        print(f"{direction}: {len(items)} items -> {path}")


if __name__ == "__main__":
    main()
