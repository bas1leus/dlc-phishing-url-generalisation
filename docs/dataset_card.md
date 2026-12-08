# Dataset card — PhiUSIIL Phishing URL Dataset

| Field | Value |
|---|---|
| Source | UCI Machine Learning Repository, id 967 — https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+website |
| Mirror | Mendeley Data, DOI 10.17632/shwpxscxy2 |
| Authors | Arvind Prasad, Shalini Chandra |
| Paper | Computers & Security (2024), 103545, doi:10.1016/j.cose.2023.103545 |
| License | CC BY 4.0 |
| Size | 235,795 URLs: 134,850 legitimate, 100,945 phishing (≈57% / 43%) |
| File | `PhiUSIIL_Phishing_URL_Dataset.csv` (≈54 MB), 56 columns |
| Original labels | `1` = legitimate, `0` = phishing |
| Labels in this repo | `y = 1` phishing, `y = 0` legitimate |
| Columns used | `URL`, `label` only (`FILENAME` ignored; engineered features not used) |

## Preprocessing
- Strip whitespace; drop exact duplicates; drop URLs appearing with both labels.
- Registered domain extracted with `tldextract` (offline public-suffix list) and used as the group for the domain-disjoint split.

## Known risks (to verify in EDA — fill in with your numbers)
- Legitimate and phishing URLs may differ in format (scheme, `www.`, presence of a path), which can let a model separate classes by superficial cues. Check: share of URLs with a path / with `https` / with `www.` per class.
- Many URLs per domain → leakage under random splits. Check: number of URLs per registered domain, per class.
- Collection period mostly 2023, so temporal drift to current phishing is not measured.

## Ethics
Open, public data. URLs are processed as strings only and are never opened.
