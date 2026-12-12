# COE025 Project 4 — Moroccan Darija → Turkish machine translation

**Direction:** Moroccan Arabic / Darija (`ary_Arab`) → Turkish (`tur_Latn`).
**Reverse direction (bonus):** Turkish → Darija.
**Team:** Nader Ochen, Çınar Sabancı, Bashir Alzoubi.

## Team and parts

| Part | Member | What it covers | Files |
|---|---|---|---|
| 1 · Data and translation | Çınar Sabancı | FLORES+ pairing, frozen test set, NLLB direct and pivot runs (both directions), Colab notebook, run log | `src/prepare_data.py`, `src/translate.py`, `colab_run_all.ipynb`, `data/`, `outputs/`, `runs/` |
| 2 · BLEU and error analysis | Bashir Alzoubi | Corpus BLEU with paired bootstrap, checks beyond BLEU (loops, numbers, Darija vs Standard Arabic) | `src/bleu.py`, `src/error_analysis.py`, `results/bleu.md`, `results/error_analysis.md` |
| 3 · LLM judge and calibration | Nader Ochen | Three-round judge, unblinding, review sheets, Cohen's kappa; shared config and README | `src/judge.py`, `src/import_judge_sessions.py`, `src/analyze_judge.py`, `src/make_review_sheet.py`, `src/kappa.py`, `src/config.py`, `src/common.py`, `judge/`, `judge_sessions/`, `judge_private/`, `review/`, `results/judge_*`, `results/calibration_kappa.md` |

Data: FLORES+ (openlanguagedata/flores_plus), CC BY-SA 4.0. Only the 200 frozen test items and 10 prompt-tuning items are stored here.

## Who needs this translation?

Many Moroccans live, study and work in Turkey. They write and speak Darija,
not Standard Arabic, and they need to deal with Turkish offices, schools and
hospitals. Darija has very little direct parallel text with Turkish, so in
practice most tools translate it through English. This project asks: does
translating directly work better than going through English?

## What we compare

| Part | Setting |
|---|---|
| Model | `facebook/nllb-200-distilled-600M` (one many-to-many checkpoint for both routes) |
| Language tags | source code on the tokenizer; target code forced as the first generated token (`forced_bos_token_id`) |
| Direct route | `ary_Arab → tur_Latn` in one call |
| Pivot route | `ary_Arab → eng_Latn`, then `eng_Latn → tur_Latn`, same checkpoint; the English string is saved |
| Decoding | beam search, 4 beams, no sampling, same for both routes; settings, seed and date are logged |
| Test set | FLORES+ devtest; 200 items frozen with a fixed seed before any output was read |
| Metric | corpus BLEU (sacreBLEU) on the same items for both routes, with a paired bootstrap |
| Judge | LLM judge, three rounds (blind → swapped in a fresh session → reference revealed) |
| Calibration | two bilingual reviewers label 40 held-out items per direction without seeing the judge; Cohen's kappa per direction |

All settings live in `src/config.py`.

## Data

FLORES+ (`openlanguagedata/flores_plus`) is gated. Accept its terms on the
Hugging Face data card, download the `dev` and `devtest` files for
`ary_Arab` and `tur_Latn`, and put them in a folder called `flores/`.
The files are not stored in this repository; `data/MANIFEST.json` records
their SHA-256 hashes, the seed and the frozen item IDs.

## How to run

```bash
# Easiest: open colab_run_all.ipynb in Google Colab (T4 GPU) and press Run all.
pip install -r requirements.txt

# 1. Pair the two languages by (split, id) and freeze the test items
python src/prepare_data.py --flores_dir flores

# 2. Translate: direct and pivot, both directions
python src/translate.py --direction ary-tur --route both
python src/translate.py --direction tur-ary --route both

# 3. BLEU (the floor) and checks beyond BLEU
python src/bleu.py
python src/error_analysis.py

# 4. Blind sheet for the bilingual reviewers (fill it BEFORE reading judge results)
python src/make_review_sheet.py

# 5. LLM judge, three rounds (needs your own API key; or see import_judge_sessions.py)
export ANTHROPIC_API_KEY=...
python src/judge.py --direction ary-tur --dry_run   # check the prompt and cost first
python src/judge.py --direction ary-tur
python src/judge.py --direction tur-ary

# 6. Unblind the judge and list the items for bilingual review
python src/analyze_judge.py

# 7. Calibrate the judge against the reviewers
python src/kappa.py
```

## Results so far

### BLEU (the floor)

| Direction | Direct BLEU | Pivot BLEU | Direct − Pivot | 95% CI (paired bootstrap) | Items |
|---|---|---|---|---|---|
| ary_Arab → tur_Latn | 8.91 | 10.29 | -1.39 | [-2.79, -0.12] | 200 |
| tur_Latn → ary_Arab | 2.54 | 5.71 | -3.17 | [-4.23, -2.00] | 200 |

sacreBLEU signature: `nrefs:1|case:mixed|eff:no|tok:13a|smooth:exp|version:2.6.0`; 1000 bootstrap resamples, seed 2026.

### Beyond BLEU

See [`results/error_analysis.md`](results/error_analysis.md) (`python src/error_analysis.py`). Main findings:

- **Darija → Turkish:** the pivot's first step misreads Darija words. Example devtest-0628: الويدان ("rivers") becomes "whales" in English, then "balina" in Turkish.
- **Turkish → Darija:** the pivot writes mostly Standard Arabic (41/200 outputs with Standard Arabic marker words, 30/200 with Darija words). The direct route writes Darija (125/200, references 122/200) but loops on 11/200 sentences.
- **Numbers:** the pivot keeps fewer numbers into Turkish (35/40 vs 38/40); the direct route keeps fewer into Darija (24/39 vs 31/39), mostly because of the loops.

### LLM judge (3 rounds)

The judge ran without an API key: every (direction, round, batch of 25 items) was judged in its own fresh Claude session from exactly the prompts `judge.py` builds (`judge_sessions/prompts/`), and the answers were imported with `src/import_judge_sessions.py`. The A/B → route mapping (`judge_private/`) was opened only after all 600 judgments were recorded.

| Direction | Items | Direct wins | Pivot wins | Tie | Review | Position-consistent (R1 = R2) | R3 changed | Reference conflicts | Sent to bilingual review | Net (direct − pivot) [95% CI] |
|---|---|---|---|---|---|---|---|---|---|---|
| ary_Arab → tur_Latn | 100 | 33 | 36 | 14 | 17 | 84/100 (2 chose the same position twice) | 20 | 41 | 52 | -0.03 [-0.19, +0.12] |
| tur_Latn → ary_Arab | 100 | 16 | 74 | 2 | 8 | 92/100 (6 chose the same position twice) | 8 | 46 | 51 | -0.58 [-0.73, -0.43] |

Net = (direct wins − pivot wins) / items; ties and reviews count 0. 95% CI from 2000 paired bootstrap resamples of item IDs.

### Calibration (Cohen's kappa)

| Direction | Items | κ judge vs reviewers | κ Nader vs Bashir | Judge coverage (decided) | Agrees / decided | Correct / all |
|---|---|---|---|---|---|---|
| ary_Arab → tur_Latn | 20 | 0.56 | — (one reviewer) | 17/20 = 85% | 14/17 = 82% | 14/20 = 70% |
| tur_Latn → ary_Arab | 20 | 0.30 | — (one reviewer) | 20/20 = 100% | 12/20 = 60% | 12/20 = 60% |

- ary_Arab → tur_Latn: reviewed by Claude (instructor-approved stand-in; human reviewer unavailable)
- tur_Latn → ary_Arab: reviewed by Nader Ochen (native Darija speaker; judged against the Darija reference)

Honest limits: each direction has one reviewer, 20 items. The Turkish-side reviewer had an accident, so Claude reviewed that tab with the instructor's permission; since the judge is also a Claude model, that kappa is likely optimistic. Nader judged the Darija tab against the Darija reference (he does not read Turkish).

## Where things are

| Folder | Content |
|---|---|
| `data/` | frozen test items, prompt-tuning items, manifest |
| `outputs/` | one JSONL per direction and route: source, English pivot, output, reference |
| `runs/run_log.csv` | record table: one row per translation run (checkpoint revision, decoding settings, seed, date, versions, file hashes) |
| `judge/` | raw judge answers, one file per direction and round |
| `judge_private/` | hidden A/B → system mapping (read only after all rounds are recorded) |
| `review/` | blind calibration sheets and the list of items sent to bilingual review |
| `results/` | BLEU, judge summary, kappa tables |

## How the judge works

Each item's two outputs get neutral IDs (`c1`, `c2`) at random. The judge
never sees which route made which output.

1. **Round 1:** source + candidates (A = c1, B = c2). Answer A, B, tie or review.
2. **Round 2:** a new request with A and B swapped. If the judge picks the
   same translation again, it shows no position bias on that item. If not,
   the item goes to bilingual review.
3. **Round 3:** the reference is shown and the judge decides again. Any
   change, or a reference that conflicts with the source, is flagged for
   bilingual review.

The judge must quote the source facts (who, what, numbers, names, negation)
and the error spans in each candidate, so a reviewer can check its reasoning.
If the two routes give exactly the same text, the item is a tie and no API
call is made.

## Output-language check

`translate.py` also checks the script of every output (Arabic script for
Darija, Latin for Turkish). This catches outputs that copy the source
instead of translating it. It cannot tell Darija from Standard Arabic, so
the reviewers check that by hand.
