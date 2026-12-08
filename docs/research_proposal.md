# Research proposal (for approval in Week 2)

**Track:** Phishing URL detection
**Title:** Generalisation of phishing URL detectors to unseen domains
**Team:** _names_

## Problem and motivation
Phishing detectors are often evaluated with random train/test splits. Phishing campaigns reuse a domain for many URLs, so a random split places URLs from the same domain in both training and test sets. The model can memorise domains instead of learning phishing patterns, which inflates reported results. In practice a detector meets new domains every day.

## Research question
Do character-level neural detectors generalise to unseen domains, and how much of the random-split performance is explained by domain leakage?

## Hypotheses
- **H1:** Under a domain-disjoint split, a char-CNN loses less PR-AUC than TF-IDF + logistic regression, relative to a random split.
- **H0:** The PR-AUC drop is the same for both models (within seed variance).

## Data
PhiUSIIL Phishing URL Dataset (UCI #967): 235,795 URLs (134,850 legitimate, 100,945 phishing), CC BY 4.0. Only the raw `URL` string and `label` are used; the 50+ engineered page features are excluded so the comparison concerns URL-only detectors.

## Baselines and models
- TF-IDF on character 2–5 grams + logistic regression (classical baseline)
- Character-level CNN (embedding 32, kernels 3/5/7 × 128 filters, global max pooling)
- Optional: compact Transformer (Week 6), if time and CPU allow

## Evaluation
PR-AUC (main), F1, precision, recall, FPR at a threshold selected on validation; training and inference time. CNN: 3 seeds, mean ± std.

## Ablation
CNN input length: 64 / 128 / 256 characters.

## Robustness / distribution shift
1. The domain-disjoint split itself (distribution shift to unseen domains).
2. Cosmetic URL perturbations on phishing test URLs: homoglyphs, added subdomain, benign path, forced https.

## Threat model (short)
Attacker: creates phishing URLs, controls the URL string, has black-box knowledge of the detector at most; cannot modify training data or the model. Goal: evasion (phishing URL classified as legitimate).

## Constraints
CPU only, no paid services, no visiting URLs, open data only.

## Timeline
| Week | Deliverable |
|---|---|
| 1–2 | Dataset card, approved topic and hypothesis |
| 3–4 | Related-work matrix, TF-IDF baseline on both splits |
| 5 | **Midterm:** question, related work, data and splits, baseline results |
| 6–8 | CNN with 3 seeds, ablation, robustness, error analysis |
| 9 | Frozen results, replication checklist, model card |
| 10 | **Endterm:** main experiments and draft report; then final defence |
