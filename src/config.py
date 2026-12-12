"""Shared settings for every run. Change a value here, never inside a script,
so both routes and both directions always use the same settings."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "outputs"
RUNS_DIR = ROOT / "runs"
REVIEW_DIR = ROOT / "review"
RESULTS_DIR = ROOT / "results"

# Model: one many-to-many checkpoint runs both routes.
CHECKPOINT = "facebook/nllb-200-distilled-600M"

# NLLB language-and-script codes.
DARIJA = "ary_Arab"   # Moroccan Arabic (Darija)
TURKISH = "tur_Latn"
ENGLISH = "eng_Latn"  # used only inside the pivot route

# The two tested directions (source, target).
DIRECTIONS = {
    "ary-tur": (DARIJA, TURKISH),   # main direction
    "tur-ary": (TURKISH, DARIJA),   # reverse direction (bonus)
}

# Decoding: identical for every call.
NUM_BEAMS = 4
DO_SAMPLE = False
MAX_NEW_TOKENS = 200
BATCH_SIZE = 8
SEED = 2026

# Test set: frozen before looking at any output.
N_TEST = 200          # devtest items used for BLEU
N_JUDGE = 100         # first N_JUDGE frozen items also go to the LLM judge
N_CALIBRATION = 40    # judged items that the bilingual reviewers label
N_PROMPT_TUNING = 10  # dev items used only to try the judge prompt

# LLM judge.
JUDGE_MODEL = "claude-sonnet-5-5"
JUDGE_MAX_TOKENS = 1200
JUDGE_TEMPERATURE = 0.0
