# A Smart Course Analytics System

**Aspect-Aware Early Warning and Enhancement Plans for Low-Rated Online Courses**

MEAI 502 Applied Machine Learning, Effat University.

## Problem

An online course can collect weak ratings for a long time before anyone acts, and a star rating alone does not say what to fix. This project uses only the **first 20%** of a course's reviews to:

1. warn early that the course is likely to end up low-rated, and
2. turn that warning into a short improvement plan, based on what learners said about five aspects: Course, Instructor, Assessment, Technology and Workload.

A course counts as **low-rated** when the mean rating of its later 80% of reviews is at or below the 25th percentile of the 521 eligible courses (4.5417). The modelling sample is the 463 eligible courses with metadata, of which 115 (24.8%) are low-rated.

## Research question and hypothesis

**Question.** Do aspect-level features from early reviews improve the early prediction of low-rated courses, beyond course metadata and early star ratings?

**Hypothesis.** Adding aspect features (model M3) gives a higher PR-AUC than metadata and early ratings alone (model M2).

**Decision rule, set before the results.** M3 counts as better only if its mean PR-AUC gain is at least 0.02 **and** it wins in at least 4 of 5 folds.

## Key results

PR-AUC, mean ± SD over the same 5 course-level folds. Higher is better; chance level is about 0.248.

| Model | What it uses | LogReg | LightGBM | RF |
|---|---|---|---|---|
| E0 | nothing (predicts the base rate) | 0.248 ± 0.001 (no learner) | | |
| M0 | threshold on the early mean rating | 0.781 ± 0.055 (no learner) | | |
| M1 | course metadata | 0.411 ± 0.052 | 0.376 ± 0.069 | 0.352 ± 0.049 |
| M2 | M1 + early star statistics | 0.774 ± 0.051 | 0.752 ± 0.064 | 0.761 ± 0.077 |
| M4 | M2 + TF-IDF of early review text | 0.784 ± 0.054 | 0.780 ± 0.027 | 0.793 ± 0.056 |
| M3 | M2 + aspect features | 0.778 ± 0.056 | 0.744 ± 0.090 | 0.776 ± 0.090 |

The main test, M3 against M2:

| Learner | Mean PR-AUC gain ± SD, M3 minus M2 | Folds won | Pre-set rule |
|---|---|---|---|
| LogReg | +0.005 ± 0.019 | 3/5 | not met |
| LightGBM | -0.008 ± 0.075 | 2/5 | not met |
| RF | +0.015 ± 0.036 | 3/5 | not met |

M3 LightGBM, the model behind the plans, flagged 120 of 463 courses (out-of-fold predictions):

| | Flagged | Not flagged |
|---|---|---|
| **Low-rated** | 87 | 28 |
| **Not low-rated** | 33 | 315 |

### Main finding

**The hypothesis is not supported.** Aspect features add no reliable gain over early star ratings with any of the three learners. A simple threshold on the early mean rating (M0) does about as well as the learned models. Low-rated courses do get a clearly higher share of negative comments on every aspect, so the aspects remain useful for explaining a warning and writing a plan, but not for making the prediction better.

**Robustness (Notebook 11, secondary).** Across 10 repeated splits H1 still fails (at most 2 of 10 splits pass for any learner); random forest shows a small gain (+0.029 PR-AUC), part of which a placebo with shuffled aspect columns also produces. See `results/robust_summary.csv`.

## Data

The data files are **not** in this repository, because they contain review text and reviewer names. Download them from Kaggle:

| | Dataset | Files | Licence stated by the uploader |
|---|---|---|---|
| D1 | [Course Reviews on Coursera](https://www.kaggle.com/datasets/imuhammad/course-reviews-on-coursera) | `Coursera_reviews.csv`, `Coursera_courses.csv` | GPL-2 |
| D2 | [Coursera Dataset](https://www.kaggle.com/datasets/elvinrustam/coursera-dataset) | `CourseraDataset-Clean.csv`, `CourseraDataset-Unclean.csv` | CC0 (public domain) |

Check the current terms on Kaggle before reusing the data.

### Where to put the data

Put the files inside the `data/` folder. Git ignores everything there except `data/splits/`.

```
data/
├── raw/                    all four Kaggle CSV files (read by Notebook 01)
├── D2. Coursera Dataset/   a copy of CourseraDataset-Unclean.csv (read by Notebook 03)
├── interim/                notebook outputs, used as inputs by later notebooks
└── splits/                 included in this repository
```

Notebooks 02 to 10 look for this folder under the name `ML502 DataSets (Drive link)`. Create a link with that name once, from the root of the repository:

```bash
mkdir -p data/raw data/interim "data/D2. Coursera Dataset"
ln -s data "ML502 DataSets (Drive link)"
```

**After Notebook 01**, rename `data/interim/Coursera_reviews_with_course_metadata.csv` to `Coursera_reviews_with_course_metadata_EDA1.csv`. Notebook 02 expects that name.

**Files made by hand.** Notebook 01 reads two files that were completed by hand (`language_validation_reviewer1_completed.csv` and `subject_classification_quality_review_completed.csv`). They are not included, so a full rerun needs these checks to be done again.

The hand-labelled file `gold_final.csv` (600 sentences) is also not included, because it contains review text. Notebooks 05, 05b, 06 and 09 need it.

## Setup

The project was run with Python 3.12 on an Apple silicon Mac. `requirements.txt` pins every package.

```bash
git clone https://github.com/eswaid/MEAI502_SmartCourseAnalytics.git
cd MEAI502_SmartCourseAnalytics
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -c "import nltk; nltk.download('punkt_tab')"
```

Then choose `.venv` as the notebook kernel. Good to know:

- Notebook 01 was run on Google Colab, outside this environment. It installs its own language detection packages and keeps temporary databases in `/content/`. Change that folder if you run it elsewhere.
- LightGBM on a Mac also needs `brew install libomp`.
- **Never load PyTorch and LightGBM in the same session**; together they crash Python. Use a fresh kernel for each notebook.
- Notebook 10 needs an Apple GPU (MPS) and a local copy of `bert-base-uncased`, which Notebook 06 downloads.
- Shared settings are in `configs/config.yaml`. The seed is 42 everywhere.
- Notebooks stop, or check for a match, instead of overwriting an existing output.

## Run order

Files are in `data/interim/` unless noted. Each notebook starts with a full list of its inputs and outputs.

| Step | Notebook | Main inputs | Main outputs |
|---|---|---|---|
| 1 | `01_Data_Audit_and_Exploration` (Colab) | Kaggle files in `data/raw/` | `Coursera_reviews_with_course_metadata.csv` (then renamed), `course_metadata_D1_D2_one_row_per_course.csv`, `eligible_courses*.csv` |
| 2 | `02_Data_Preprocessing` | Step 1 | `course_split_label_first20.csv`, `review_split_assignment_first20.csv` |
| 3 | `03_Baselines` (historical results; folds and features still used) | Step 2, D2 | `folds_463.csv`, `baseline_features_463_first20.csv` |
| 4 | `03b_Baselines_Fair` (E0, M0, M1, M2, M4) | Steps 2 and 3 | `baseline_v2_*.csv` |
| 5 | `04_Annotation_Prep` | Steps 2 and 3 | Blank labelling sheets; hand labelling then gives `gold_final.csv` |
| 6 | `05_Model1_Aspects` (version 1, kept for the record) | Steps 2 and 3, `gold_final.csv` | `model1_gold_eval.csv` |
| 7 | `05b_Model1_Aspects_v2` (used from here on) | Same as step 6, plus its scores | `model1_aspect_predictions_first20_v2.csv`, `model1_gold_eval_v2.csv` |
| 8 | `06_Model2_Sentiment` (BERT) | Step 7, `gold_final.csv` | `model2_sentiment_predictions_first20.csv`, `model2_gold_eval.csv` |
| 9 | `07_M3_Aspect_Features` (main test) | Steps 3, 4, 7 and 8 | `aspect_features_463_first20.csv`, `m3_*.csv` |
| 10 | `08_Enhancement_Plans` | Steps 3, 7, 8 and 9 | `m3_shap_per_course_first20.csv`, `plan_priorities_first20.csv`, rating sheets |
| 11 | `09_RF_Cost_Errors` | Steps 2 to 10, `gold_final.csv` | `rf_*.csv`, `cost_classical_first20.csv`, `error_analysis_first20.md` |
| 12 | `10_Cost_Deep` | Steps 7 and 8 | `cost_deep_first20.csv` |
| 13 | `09b_Followups` | Steps 4, 11 and 12 | `cost_deep_first20_v2.csv`, `error_analysis_first20_v2.md`, `rf_comparisons_first20.csv` |
| 14 | `11_Robustness` (secondary: 10 repeated splits and a placebo; about 28 min per seed) | Steps 2, 3, 4, 9 and 11 | `robust_results_by_fold.csv`, `robust_comparisons_by_seed.csv`, `robust_summary.csv` |

## Repository layout

```
configs/      config.yaml, all shared settings
data/splits/  course-level folds and labels (no review text)
notebooks/    Notebooks 01 to 11, with saved outputs
src/          text_utils.py (sentence splitter), helpers.py (saving, threshold, metrics)
results/      metric tables, robustness results, aggregate tables behind the paper's numbers,
              error analysis, blinded plans and their ratings (no review text, no names)
docs/         project website (index.html) and the paper (paper.pdf)
```

The notebooks import `src/text_utils.py`. They define the other helpers inline; `src/helpers.py` is a documented copy for reference. Some notebooks mention `CLAUDE.md` and `REPRODUCIBILITY.md`. These are internal notes that are not included; this README covers the same setup steps.

**Privacy.** Comments in `results/` are paraphrased, not quoted. Saved outputs that showed review text or reviewer names were cleared in Notebooks 01 and 04, and personal file paths were made relative. Notebook 03b was saved without outputs; its results are in `results/baseline_v2_*.csv`.

## Limitations

- **Small sample.** There are 463 courses and 115 low-rated ones, so results vary between folds and small gains cannot be detected.
- **Weak aspect detection.** Model 1 v2 has a macro F1 of 0.485 on the 600 hand-labelled sentences, and only 0.190 for Workload. This may hide some of the value of aspects.
- **Missed complaints.** Model 2 finds 42% of the negative sentence and aspect pairs, so negative shares are understated.
- **One platform and period.** The reviews are from Coursera, in English, from 2015 to 2020. Reviewers choose to write, so they do not represent all learners.
- **Design changed after seeing scores.** The Model 1 v2 changes were chosen after the version 1 hand-label scores were seen.
- **One window.** The results use the first 20% of reviews. The 25% window listed in `config.yaml` is not reported here.
- **Not causal.** SHAP shows what the model relied on, not why a course is rated low. The plans were scored by two raters but not tested in real courses.

## Team

- Eman Swaid
- Manal Asrar

Supervisor: Dr. Naila Marir, Effat University.

## Links

Paper: [docs/paper.pdf](docs/paper.pdf) | Slides: _to be added_ | Website: https://eswaid.github.io/MEAI502_SmartCourseAnalytics/
