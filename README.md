# Generalisation of Phishing URL Detectors to Unseen Domains

Course project for **Deep Learning in Cybersecurity** (Astana IT University, 2026–2027),
track: *phishing URL detection*.

## Research question

Do character-level neural detectors of phishing URLs generalise to domains not seen
during training, and how much of the performance reported on random splits is
explained by domain leakage?

## Hypotheses

- **H1** — under a domain-disjoint split, a character-level CNN loses less PR-AUC
  than a TF-IDF + logistic-regression baseline, relative to a random split.
- **H0** — the PR-AUC drop between the random and domain-disjoint splits is the same
  for both models (within seed variance). A negative result is an acceptable outcome.

## Datasets

The project is built on one primary, openly licensed dataset, with a strong secondary
benchmark for cross-dataset validation and live feeds for freshness testing.
Full details and sources: see [`DATASETS.md`](DATASETS.md).

| Dataset | Role | Size | License | Source |
|---|---|---|---|---|
| **PhiUSIIL Phishing URL Dataset** | Primary (train/test) | 235,795 URLs | CC BY 4.0 | UCI id 967 |
| **ISCX-URL2016** | Secondary (cross-dataset) | 36,007 URLs | Open (research) | UNB / CIC |
| **PhishTank / OpenPhish** | Live freshness check | streaming | varies | public feeds |

### Primary dataset at a glance

**PhiUSIIL Phishing URL Dataset** — UCI Machine Learning Repository, id 967.

- **URL:** https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+website
- **Mirror:** Mendeley Data, DOI `10.17632/shwpxscxy2`
- **Size:** 235,795 URLs — 134,850 legitimate (~57%), 100,945 phishing (~43%)
- **Used columns:** `URL` and `label` only (the 50+ engineered page features are excluded)
- **Label convention in this repo:** `y = 1` phishing, `y = 0` legitimate
  (inverted from the original, where `1 = legitimate`)

## Models

- **Baseline:** TF-IDF on character 2–5 grams + logistic regression
- **Neural:** character-level CNN (PyTorch) — embedding, multi-kernel Conv1d,
  global max pooling, Adam + early stopping

## Metrics

PR-AUC (main), ROC-AUC, F1, precision, recall, FPR, training time, inference time.
The decision threshold is selected on the validation set (max F1) and fixed for the test set.

## Repository structure

```
├── README.md               # you are here
├── DATASETS.md             # dataset cards and sources
├── run_experiments.py      # main experiment (splits × models × seeds)
├── src/                    # data loading, splits, models, metrics, robustness
├── scripts/download_data.py
├── notebooks/01_eda.ipynb  # exploratory analysis
├── tests/test_splits.py    # leakage-free split checks
├── docs/                   # proposal, dataset/model cards, related work
├── assignments/            # course assignments A1–A4
├── data/                   # raw data (not committed) and saved splits
└── results/                # metrics, summaries, misclassified URLs
```

## How to run

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/download_data.py                     # -> data/raw/phiusiil_urls.csv
pytest -q                                           # sanity checks on splitting

python run_experiments.py --models tfidf --sample 30000   # quick check
python run_experiments.py                                 # main run, CNN with 3 seeds
```

## Citation

Prasad, A. & Chandra, S. (2024). PhiUSIIL: A diverse security profile empowered
phishing URL detection framework based on similarity index and incremental learning.
*Computers & Security*, 103545. https://doi.org/10.1016/j.cose.2023.103545 —
dataset licensed CC BY 4.0. URLs are analysed as strings only; no URL is visited.

## Authors

See `docs/contribution.md`.
