"""Corpus BLEU for both routes on the same frozen items, per direction.

BLEU is the floor: it counts word-sequence overlap with one reference, so it
misses meaning and is harsh on rich morphology (Turkish suffixes, Darija
clitics). A paired bootstrap over item IDs gives the uncertainty of the
direct-minus-pivot difference.

Usage:
    python src/bleu.py
"""

import random

import sacrebleu

import config as C
from common import read_jsonl

N_BOOT = 1000


def load(direction, route):
    path = C.OUT_DIR / f"{direction}_{route}.jsonl"
    return {r["item_id"]: r for r in read_jsonl(path)} if path.exists() else None


BLEU = sacrebleu.BLEU()


def corpus_bleu(hyps, refs):
    return BLEU.corpus_score(hyps, [refs])


def paired_bootstrap(ids, direct, pivot, seed=C.SEED):
    """Resample item IDs with both outputs attached; return the 95% interval
    of BLEU(direct) - BLEU(pivot)."""
    rng = random.Random(seed)
    diffs = []
    for _ in range(N_BOOT):
        sample = [rng.choice(ids) for _ in ids]
        refs = [direct[i]["reference"] for i in sample]
        d = corpus_bleu([direct[i]["hypothesis"] for i in sample], refs).score
        p = corpus_bleu([pivot[i]["hypothesis"] for i in sample], refs).score
        diffs.append(d - p)
    diffs.sort()
    return diffs[int(0.025 * N_BOOT)], diffs[int(0.975 * N_BOOT) - 1]


def main():
    lines = ["| Direction | Direct BLEU | Pivot BLEU | Direct − Pivot | 95% CI (paired bootstrap) | Items |",
             "|---|---|---|---|---|---|"]
    signature = None
    for direction in C.DIRECTIONS:
        direct, pivot = load(direction, "direct"), load(direction, "pivot")
        if not direct or not pivot:
            print(f"skip {direction}: outputs missing")
            continue
        ids = sorted(set(direct) & set(pivot))
        assert len(ids) == len(direct) == len(pivot), "routes must cover the same items"
        refs = [direct[i]["reference"] for i in ids]
        b_d = corpus_bleu([direct[i]["hypothesis"] for i in ids], refs)
        b_p = corpus_bleu([pivot[i]["hypothesis"] for i in ids], refs)
        lo, hi = paired_bootstrap(ids, direct, pivot)
        signature = BLEU.get_signature()
        src, tgt = C.DIRECTIONS[direction]
        lines.append(f"| {src} → {tgt} | {b_d.score:.2f} | {b_p.score:.2f} | "
                     f"{b_d.score - b_p.score:+.2f} | [{lo:+.2f}, {hi:+.2f}] | {len(ids)} |")

    text = "\n".join(lines)
    if signature:
        text += f"\n\nsacreBLEU signature: `{signature}`; {N_BOOT} bootstrap resamples, seed {C.SEED}.\n"
    C.RESULTS_DIR.mkdir(exist_ok=True)
    (C.RESULTS_DIR / "bleu.md").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
