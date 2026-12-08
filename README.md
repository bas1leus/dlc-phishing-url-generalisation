# Generalisation of Phishing URL Detectors to Unseen Domains

Course project for **Deep Learning in Cybersecurity**

## Team

- Student 1: Arystan
- Student 2:

## Problem

Phishing detectors are usually evaluated with random train/test splits. But a phishing
campaign reuses one domain for many URLs, so a random split places URLs from the same
domain in both train and test. The model can memorise domains instead of learning
phishing patterns, which inflates the reported results. In practice, a detector meets
new domains every day.

## Research question

Do character-level neural detectors of phishing URLs generalise to domains not seen
during training, and how much of the performance reported on random splits is explained
by domain leakage?

## Data

| Source | Use | Labels |
| --- | --- | --- |
| [PhiUSIIL](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+website) (235,795 URLs, CC BY 4.0) | train, validation, own test | original labels (inverted) |
| [ISCX-URL2016](https://www.unb.ca/cic/datasets/url-2016.html) (36,007 URLs) | cross-dataset test | provided |

Rules:

- Split by registered domain, never by URL.
- Fit character and TF-IDF vocabularies on the train split only.
- Choose the decision threshold on the validation split only.

## Models

- Baselines: TF-IDF + logistic regression
- Neural: character-level CNN

## Evaluation

- PR-AUC, F1, precision, recall, false positive rate, training and inference time
- At least 3 random seeds
- Ablation: input length 64 / 128 / 256 characters
- Distribution shift: unseen domains (domain-disjoint split)
- Robustness: URL perturbations (homoglyphs, added subdomain, benign path, forced https)
- Error analysis

## Plan

- Get topic approval
- Download PhiUSIIL
- EDA and dataset card
- Build random and domain-disjoint splits
- Train baselines
- Train neural models
- Ablation and robustness tests
- Report, model card, slides

## Results

To be added.
