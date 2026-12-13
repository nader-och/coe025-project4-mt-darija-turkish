"""Checks that go beyond BLEU, on the same frozen items and both routes.

For each direction and route:
  - repetition loops (the output repeats the same words again and again)
  - numbers kept: every number in the source also appears in the output
  - wrong-script flags from translate.py (some are false alarms on Latin names)
  - identical outputs (direct == pivot)
For outputs in Darija (Turkish -> Darija):
  - Darija vs Standard Arabic (MSA) marker words: did the route really write Darija?
  - Arabic diacritics, and BLEU with diacritics removed

Usage:
    python src/error_analysis.py
"""

import re

import sacrebleu

import config as C
from common import read_jsonl

DARIJA_MARKERS = {"ديال", "ديالو", "ديالها", "ديالهم", "كاين", "كاينة", "كاينين", "هاد", "هادي",
                  "هادا", "دابا", "بزاف", "ماشي", "غادي", "واش", "باش", "حيت", "فين", "شي", "بحال", "واخا"}
MSA_MARKERS = {"الذي", "التي", "الذين", "هذا", "هذه", "تم", "قد", "ليس", "سوف", "لقد", "حيث"}
DIACRITICS = re.compile("[ً-ْٰ]")
ARABIC_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")


def words(text):
    return re.findall(r"\w+", DIACRITICS.sub("", text))


def has_any(text, markers):
    return any(w in markers for w in words(text))


def is_loop(text):
    toks = text.split()
    return len(toks) > 8 and len(set(toks)) / len(toks) < 0.5


def numbers(text):
    return re.findall(r"\d+", text.translate(ARABIC_DIGITS).replace(",", "").replace(".", ""))


def numbers_kept(src, hyp):
    need = numbers(src)
    have = numbers(hyp)
    return all(n in have for n in need)


def load(direction, route):
    return read_jsonl(C.OUT_DIR / f"{direction}_{route}.jsonl")


def main():
    out = ["# Error analysis (beyond BLEU)\n",
           "| Direction | Route | Repetition loops | Numbers kept (items with numbers) | Wrong-script flags | Avg. length / reference |",
           "|---|---|---|---|---|---|"]
    darija = ["\n## Did the Turkish → Darija outputs really use Darija?\n",
              "| Text | Sentences with Darija words | Sentences with Standard Arabic words | Outputs with diacritics | BLEU | BLEU without diacritics |",
              "|---|---|---|---|---|---|"]
    identical = []
    for direction in C.DIRECTIONS:
        rows = {route: load(direction, route) for route in ("direct", "pivot")}
        n = len(rows["direct"])
        identical.append(f"{direction}: {sum(a['hypothesis'].strip() == b['hypothesis'].strip() for a, b in zip(rows['direct'], rows['pivot']))}/{n}")
        for route, rs in rows.items():
            with_nums = [r for r in rs if numbers(r["source"])]
            kept = sum(numbers_kept(r["source"], r["hypothesis"]) for r in with_nums)
            ratio = sum(len(r["hypothesis"].split()) / max(1, len(r["reference"].split())) for r in rs) / n
            out.append(f"| {direction} | {route} | {sum(is_loop(r['hypothesis']) for r in rs)}/{n} | "
                       f"{kept}/{len(with_nums)} | {sum(not r['target_script_ok'] for r in rs)} | {ratio:.2f} |")
        if C.DIRECTIONS[direction][1] == C.DARIJA:
            refs = [r["reference"] for r in rows["direct"]]
            texts = [("reference", refs, None)] + [(route, [r["hypothesis"] for r in rs], route) for route, rs in rows.items()]
            for name, hyps, route in texts:
                if route:
                    bleu = sacrebleu.corpus_bleu(hyps, [refs]).score
                    bleu_nd = sacrebleu.corpus_bleu([DIACRITICS.sub("", h) for h in hyps],
                                                    [[DIACRITICS.sub("", r) for r in refs]]).score
                    b1, b2 = f"{bleu:.2f}", f"{bleu_nd:.2f}"
                else:
                    b1 = b2 = "—"
                darija.append(f"| {name} | {sum(has_any(t, DARIJA_MARKERS) for t in hyps)}/{n} | "
                              f"{sum(has_any(t, MSA_MARKERS) for t in hyps)}/{n} | "
                              f"{sum(bool(DIACRITICS.search(t)) for t in hyps)}/{n} | {b1} | {b2} |")
    text = "\n".join(out) + "\n\nIdentical direct/pivot outputs: " + ", ".join(identical) + "\n" + "\n".join(darija)
    text += ("\n\nMarker words are a rough check: Darija words such as ديال, دابا, بزاف, واش; "
             "Standard Arabic words such as الذي, التي, تم, سوف. Wrong-script flags include false alarms "
             "on sentences that keep Latin names (e.g. \"Dunlap broadsides\", \"ADT\").\n")
    (C.RESULTS_DIR / "error_analysis.md").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
