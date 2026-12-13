"""Translate the frozen test items with NLLB, by the direct or the pivot route.

Direct: source -> target in one call.
Pivot:  source -> eng_Latn, then eng_Latn -> target, with the same checkpoint.
        The English string is saved so a reviewer can see which step failed.

Usage:
    python src/translate.py --direction ary-tur --route both
    python src/translate.py --direction tur-ary --route both
"""

import argparse
import platform
import random
import time

import numpy as np
import torch
import transformers
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

import config as C
from common import (append_csv, file_sha256, in_expected_script, now_utc,
                    read_jsonl, write_jsonl)


def set_seed(seed):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


class NLLBTranslator:
    def __init__(self, checkpoint=C.CHECKPOINT):
        self.tok = AutoTokenizer.from_pretrained(checkpoint)
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = AutoModelForSeq2SeqLM.from_pretrained(checkpoint).to(self.device).eval()
        self.revision = getattr(self.model.config, "_commit_hash", None) or "unknown"
        self.truncated = 0

    @torch.no_grad()
    def translate(self, texts, src, tgt):
        """Translate a list of strings from src to tgt (NLLB codes)."""
        out = []
        target_id = self.tok.convert_tokens_to_ids(tgt)
        for i in range(0, len(texts), C.BATCH_SIZE):
            self.tok.src_lang = src
            batch = self.tok(texts[i:i + C.BATCH_SIZE], return_tensors="pt",
                             padding=True).to(self.device)
            ids = self.model.generate(
                **batch,
                forced_bos_token_id=target_id,   # force the target language
                num_beams=C.NUM_BEAMS,
                do_sample=C.DO_SAMPLE,
                max_new_tokens=C.MAX_NEW_TOKENS,
            )
            # an output with no end token stopped at the length cap
            eos = self.tok.eos_token_id
            self.truncated += sum(int(eos not in row[2:].tolist()) for row in ids.cpu())
            out.extend(self.tok.batch_decode(ids, skip_special_tokens=True))
        return out


def run(translator, direction, route, items):
    src, tgt = C.DIRECTIONS[direction]
    src_key, tgt_key = ("ary", "tur") if src == C.DARIJA else ("tur", "ary")
    sources = [it[src_key] for it in items]

    start = time.time()
    english = None
    if route == "direct":
        hyps = translator.translate(sources, src, tgt)
    else:
        english = translator.translate(sources, src, C.ENGLISH)
        hyps = translator.translate(english, C.ENGLISH, tgt)
    seconds = round(time.time() - start, 1)

    rows = []
    for k, it in enumerate(items):
        row = {
            "item_id": it["item_id"],
            "direction": direction,
            "route": route,
            "source": it[src_key],
            "reference": it[tgt_key],
            "hypothesis": hyps[k],
            "target_script_ok": in_expected_script(hyps[k], tgt),
        }
        if english is not None:
            row["english_pivot"] = english[k]
        rows.append(row)
    return rows, seconds


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--direction", choices=list(C.DIRECTIONS), required=True)
    ap.add_argument("--route", choices=["direct", "pivot", "both"], default="both")
    ap.add_argument("--set", dest="which", choices=["test", "tuning"], default="test",
                    help="test = frozen devtest items; tuning = dev items for the judge prompt")
    ap.add_argument("--limit", type=int, default=None, help="first N items only (smoke test)")
    args = ap.parse_args()

    set_seed(C.SEED)
    if args.which == "test":
        items = read_jsonl(C.DATA_DIR / "test_frozen.jsonl")
        items = sorted(items, key=lambda r: r["order"])[: args.limit]
        out_dir = C.OUT_DIR
    else:
        items = read_jsonl(C.DATA_DIR / "prompt_tuning_dev.jsonl")[: args.limit]
        out_dir = C.OUT_DIR / "tuning"

    translator = NLLBTranslator()
    routes = ["direct", "pivot"] if args.route == "both" else [args.route]
    for route in routes:
        rows, seconds = run(translator, args.direction, route, items)
        suffix = f"_limit{args.limit}" if args.limit else ""
        out = out_dir / f"{args.direction}_{route}{suffix}.jsonl"
        write_jsonl(out, rows)
        if args.which == "tuning":
            print(f"tuning {args.direction} {route} -> {out}")
            continue
        bad_script = sum(not r["target_script_ok"] for r in rows)
        append_csv(C.RUNS_DIR / "run_log.csv", {
            "date": now_utc(),
            "direction": args.direction,
            "route": route,
            "checkpoint": C.CHECKPOINT,
            "model_revision": translator.revision,
            "num_beams": C.NUM_BEAMS,
            "do_sample": C.DO_SAMPLE,
            "max_new_tokens": C.MAX_NEW_TOKENS,
            "batch_size": C.BATCH_SIZE,
            "seed": C.SEED,
            "n_items": len(rows),
            "wrong_script_outputs": bad_script,
            "seconds": seconds,
            "transformers": transformers.__version__,
            "torch": torch.__version__,
            "machine": f"{platform.system()} {platform.machine()}",
            "device": translator.device + (f" ({torch.cuda.get_device_name(0)})" if translator.device == "cuda" else ""),
            "output_file": out.name,
            "output_sha256": file_sha256(out),
            "test_frozen_sha256": file_sha256(C.DATA_DIR / "test_frozen.jsonl"),
        })
        print(f"{args.direction} {route}: {len(rows)} items in {seconds}s, "
              f"{bad_script} outputs in the wrong script -> {out.name}")
    if translator.truncated:
        print(f"warning: {translator.truncated} outputs may be truncated at "
              f"{C.MAX_NEW_TOKENS} tokens")


if __name__ == "__main__":
    main()
