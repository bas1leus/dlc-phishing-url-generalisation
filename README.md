# Generalisation of Phishing URL Detectors to Unseen Domains

A course project for **Deep Learning in Cybersecurity**.

## About

This project looks at a common weakness in how phishing detectors are evaluated.
Most papers report high accuracy on a random train/test split, but phishing campaigns
reuse the same domain across many URLs. A random split silently leaks those domains
into the test set, so the model can pass by memorising domain names instead of actually
learning what a phishing URL looks like.

We test this directly: train a character-level CNN and a simple TF-IDF baseline on
two kinds of splits — a random one and a domain-disjoint one — and compare how much
each model loses when it must recognise phishing URLs from domains it has never seen.

## Author

Arystan

## Main question

> Does a character-level neural detector keep its accuracy on unseen domains, and how
> much of the score on a random split is just domain leakage?

## Data

- **[PhiUSIIL Phishing URL Dataset](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+website)**
  (UCI id 967, CC BY 4.0) — 235,795 URLs, used for train / validation / test.
- **[ISCX-URL2016](https://www.unb.ca/cic/datasets/url-2016.html)**
  (UNB) — ~36,000 URLs, kept aside as an extra cross-dataset check.

Only the raw URL string and its label are used; no URL is ever opened.

## Approach

- **Baseline:** TF-IDF over character n-grams + logistic regression.
- **Neural model:** a character-level CNN (embedding + multi-kernel convolutions +
  global max pooling).
- **Splits:** random (stratified) vs domain-disjoint (all URLs of one registered
  domain in exactly one split).
- **Metrics:** PR-AUC as the main score, plus F1, precision, recall and false positive
  rate at a threshold tuned on validation.

## What is planned

1. Download the dataset and explore it (EDA).
2. Build the random and domain-disjoint splits.
3. Train the baseline, then the CNN (several seeds).
4. Ablations (e.g. URL length) and a robustness check with small URL perturbations.
5. Compare the drop in PR-AUC between the two splits and write up the result — including
   the case where the two models behave the same.

## Status

Work in progress — results will be added here.
