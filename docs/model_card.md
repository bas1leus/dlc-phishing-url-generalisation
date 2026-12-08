# Model card — char-CNN phishing URL detector (fill after Week 9)

## Model details
Character-level CNN, PyTorch. Embedding 32; Conv1d kernels 3/5/7 × 128 filters; global max pooling; dropout 0.3; sigmoid output. Adam (lr 1e-3), early stopping on validation PR-AUC. Input: first `max_len` characters of the URL.

## Intended use
Research and teaching: scoring URL strings as phishing / legitimate. **Not** intended as a standalone production blocker.

## Training data
PhiUSIIL (see `dataset_card.md`), domain-disjoint 70/15/15 split, seed 42.

## Metrics (test, unseen domains, mean ± std over 3 seeds)
| PR-AUC | F1 | Precision | Recall | FPR | Threshold |
|---|---|---|---|---|---|
| | | | | | |

## Robustness
Recall drop under perturbations (from `results/robustness_main.csv`):
| Homoglyph | Add subdomain | Benign path | Force https |
|---|---|---|---|
| | | | |

## Limitations
- URL-only: ignores page content, certificates, WHOIS, hosting.
- Data mostly from 2023; performance on newer phishing is unknown.
- Possible format bias between classes (see EDA).

## Ethical considerations
False positives block legitimate sites; false negatives expose users. The threshold should be set for the deployment's acceptable FPR.
