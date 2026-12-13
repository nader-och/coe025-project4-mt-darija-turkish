"""Build the paired Darija-Turkish set from FLORES+ and freeze the test items.

FLORES+ (openlanguagedata/flores_plus) is gated: accept its terms on the
Hugging Face data card, then download the dev and devtest files for
ary_Arab and tur_Latn and put them in one folder, for example:

    flores/dev/ary_Arab.parquet      flores/devtest/ary_Arab.parquet
    flores/dev/tur_Latn.parquet      flores/devtest/tur_Latn.parquet

Usage:
    python src/prepare_data.py --flores_dir flores
"""

import argparse
import json
import random
import sys
from pathlib import Path

import pandas as pd

import config as C
from common import file_sha256, now_utc, write_jsonl

SPLITS = ("dev", "devtest")
LANGS = (C.DARIJA, C.TURKISH)


def guess_split(path, df):
    if "split" in df.columns:
        return None  # rows carry their own split
    for part in reversed(path.parts):
        if part in SPLITS:
            return part
    for s in sorted(SPLITS, key=len, reverse=True):  # "devtest" before "dev"
        if s in path.name:
            return s
    raise ValueError(f"Cannot tell the split of {path}")


def guess_lang(path, df):
    if {"iso_639_3", "iso_15924"} <= set(df.columns):
        codes = (df["iso_639_3"] + "_" + df["iso_15924"]).unique()
        if len(codes) == 1:
            return codes[0]
    for lang in LANGS:
        if lang in path.name:
            return lang
    return None


def load_flores(folder):
    frames, inputs = [], []
    for path in sorted(Path(folder).rglob("*")):
        if path.suffix not in {".parquet", ".jsonl"}:
            continue
        df = pd.read_parquet(path) if path.suffix == ".parquet" else pd.read_json(path, lines=True)
        lang = guess_lang(path, df)
        if lang not in LANGS:
            continue
        split = guess_split(path, df)
        if split is not None:
            df = df.assign(split=split)
        df = df.assign(lang=lang)
        frames.append(df)
        inputs.append({"file": str(path), "sha256": file_sha256(path), "rows": len(df)})
    if not frames:
        sys.exit(f"No {LANGS} files found under {folder}")
    return pd.concat(frames, ignore_index=True), inputs


def pair(df):
    keep = ["split", "id", "text", "url", "domain", "topic"]
    keep = [c for c in keep if c in df.columns]
    sides = {}
    for lang in LANGS:
        side = df[df["lang"] == lang][keep]
        dup = side.duplicated(["split", "id"]).sum()
        if dup:
            sys.exit(f"{lang}: {dup} duplicated (split, id) keys")
        sides[lang] = side
    a = sides[C.DARIJA].rename(columns={"text": "ary"})
    b = sides[C.TURKISH][["split", "id", "text"]].rename(columns={"text": "tur"})
    joined = a.merge(b, on=["split", "id"], how="inner", validate="one_to_one")
    for lang, side in sides.items():
        missing = len(side) - len(joined)
        if missing:
            print(f"warning: {missing} {lang} rows have no partner and were dropped")
    return joined.sort_values(["split", "id"]).reset_index(drop=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--flores_dir", required=True)
    ap.add_argument("--force", action="store_true",
                    help="overwrite an existing frozen test set")
    args = ap.parse_args()

    frozen_path = C.DATA_DIR / "test_frozen.jsonl"
    if frozen_path.exists() and not args.force:
        sys.exit("test_frozen.jsonl already exists. The test set is frozen; "
                 "use --force only if no output has been looked at yet.")

    df, inputs = load_flores(args.flores_dir)
    paired = pair(df)
    counts = paired["split"].value_counts().to_dict()
    print("paired sentences per split:", counts)

    records = []
    for r in paired.to_dict("records"):
        r["item_id"] = f"{r['split']}-{int(r['id']):04d}"
        records.append(r)
    write_jsonl(C.DATA_DIR / "flores_ary_tur_paired.jsonl", records)

    rng = random.Random(C.SEED)
    devtest = [r for r in records if r["split"] == "devtest"]
    dev = [r for r in records if r["split"] == "dev"]
    test = rng.sample(devtest, C.N_TEST)
    for i, r in enumerate(test):
        r["order"] = i
        r["in_judge"] = i < C.N_JUDGE
        r["in_calibration"] = i < C.N_CALIBRATION
    tuning = rng.sample(dev, C.N_PROMPT_TUNING)

    write_jsonl(frozen_path, test)
    write_jsonl(C.DATA_DIR / "prompt_tuning_dev.jsonl", tuning)

    manifest = {
        "created": now_utc(),
        "dataset": "openlanguagedata/flores_plus",
        "languages": list(LANGS),
        "input_files": inputs,
        "paired_counts": counts,
        "seed": C.SEED,
        "n_test": C.N_TEST,
        "n_judge": C.N_JUDGE,
        "n_calibration": C.N_CALIBRATION,
        "n_prompt_tuning": C.N_PROMPT_TUNING,
        "test_frozen_sha256": file_sha256(frozen_path),
    }
    with open(C.DATA_DIR / "MANIFEST.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"froze {len(test)} devtest items -> {frozen_path}")
    print(f"sha256 {manifest['test_frozen_sha256']}")


if __name__ == "__main__":
    main()
