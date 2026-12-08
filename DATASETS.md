# Datasets

This document lists every dataset used or planned for the project, its role, and its
exact source. All data is open and used as URL strings only — no URL is ever visited.

## 1. PhiUSIIL Phishing URL Dataset — primary

| Field | Value |
|---|---|
| **Role** | Primary train / validation / test |
| **Source** | UCI Machine Learning Repository, id 967 |
| **Link** | https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+website |
| **Mirror** | Mendeley Data, DOI `10.17632/shwpxscxy2` |
| **Authors** | Arvind Prasad, Shalini Chandra |
| **Paper** | *Computers & Security* (2024), 103545 — https://doi.org/10.1016/j.cose.2023.103545 |
| **License** | CC BY 4.0 |
| **Size** | 235,795 URLs: 134,850 legitimate (~57%), 100,945 phishing (~43%) |
| **File** | `PhiUSIIL_Phishing_URL_Dataset.csv` (~54 MB), 56 columns |
| **Original labels** | `1` = legitimate, `0` = phishing |
| **Labels in this repo** | `y = 1` phishing, `y = 0` legitimate (inverted) |
| **Columns used** | `URL`, `label` only (engineered features and `FILENAME` are ignored) |

**Why it fits the research question:** it is large, openly licensed, and URLs are
grouped by registered domain, which is exactly what is needed to build a
domain-disjoint (leakage-free) split.

**Download:** `scripts/download_data.py` (via `ucimlrepo.fetch_ucirepo(id=967)`).

## 2. ISCX-URL2016 — secondary (cross-dataset validation)

| Field | Value |
|---|---|
| **Role** | Cross-dataset generalisation check (train on PhiUSIIL, test on ISCX-URL2016) |
| **Source** | Canadian Institute for Cybersecurity (CIC), University of New Brunswick |
| **Link** | https://www.unb.ca/cic/datasets/url-2016.html |
| **License** | Open for academic research (UNB/CIC terms) |
| **Size** | ~36,000 URLs, 5 categories (benign, spam, phishing, malware, defacement) |
| **Content** | Raw URL strings plus 79 lexical/host-based features |

**Why it is useful:** a different collection procedure and time period than PhiUSIIL,
so it is a genuine out-of-distribution test of how the detector generalises.

## 3. PhishTank / OpenPhish — live freshness check (optional)

| Field | Value |
|---|---|
| **Role** | Freshness / robustness spot-check on recently reported phishing URLs |
| **Source** | https://www.phishtank.com ; https://openphish.com |
| **License** | Public API / feed (respect each provider's terms) |
| **Size** | Streaming, grows daily |

**Why it is useful:** PhiUSIIL was collected mostly in 2023. A small live sample
checks for temporal drift. URLs are still only scored as strings, never opened.

## Datasets for course assignments A1–A4 (per syllabus)

These belong to the four practical assignments, not the main project, but they are
listed here for completeness.

| Assignment | Task | Dataset | Source |
|---|---|---|---|
| A1 | Leakage-free prep, MLP intrusion detection | **CIC-IDS2017** | https://www.unb.ca/cic/datasets/ids-2017.html |
| A2 | Char-CNN phishing URLs; LSTM/GRU log sequences | **PhiUSIIL**; **Loghub HDFS_v1** | https://archive.ics.uci.edu/dataset/967 ; https://github.com/logpai/loghub |
| A3 | Autoencoder anomaly detection; Transformer URL classifier | **CIC-IDS2017**; **PhiUSIIL** | as above |
| A4 | Robustness + mitigation, inference monitoring | course-provided | — |
| (optional) | Malware track | **EMBER** | https://github.com/elastic/ember |

## Data hygiene

- Raw datasets are **not committed** to Git (`data/raw/*` is git-ignored); only the
  download script is committed.
- URLs that appear with both labels are dropped; exact duplicates are removed.
- Character and TF-IDF vocabularies are fitted on the training split only.
