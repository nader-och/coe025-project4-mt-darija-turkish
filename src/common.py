"""Small helpers used by several scripts."""

import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def write_jsonl(path, rows):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def file_sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def now_utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def append_csv(path, row):
    """Append one record to a log table, writing the header the first time."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    new = not path.exists()
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(row.keys()))
        if new:
            w.writeheader()
        w.writerow(row)


ARABIC_RANGES = [(0x0600, 0x06FF), (0x0750, 0x077F), (0x08A0, 0x08FF),
                 (0xFB50, 0xFDFF), (0xFE70, 0xFEFF)]


def script_share(text):
    """Return (arabic_share, latin_share) of the letters in a string."""
    arabic = latin = 0
    for ch in text:
        if not ch.isalpha():
            continue
        cp = ord(ch)
        if any(a <= cp <= b for a, b in ARABIC_RANGES):
            arabic += 1
        elif ch.isascii() or 0x00C0 <= cp <= 0x024F:
            latin += 1
    total = arabic + latin
    if total == 0:
        return 0.0, 0.0
    return arabic / total, latin / total


def in_expected_script(text, lang_code):
    """Cheap output-language check: is the output written in the target script?
    It catches copied sources (e.g. Turkish left untranslated in a Darija run).
    It cannot tell Darija from Standard Arabic; the reviewers check that."""
    arabic, latin = script_share(text)
    if lang_code.endswith("_Arab"):
        return arabic >= 0.8
    return latin >= 0.8
