# Course assignments

Each assignment goes in its own folder (`A1_mlp_ids/`, `A2_cnn_lstm/`, `A3_ae_transformer/`, `A4_robustness_deploy/`) with a notebook and a short report.

| # | Week | Task | Dataset | Source |
|---|---|---|---|---|
| A1 | 2 | Leakage-free data preparation, MLP intrusion detection vs. logistic regression and a tree model | CIC-IDS2017 | https://www.unb.ca/cic/datasets/ids-2017.html |
| A2 | 4 | Char-CNN for phishing URLs; LSTM/GRU for log sequences; classical baselines; error analysis | PhiUSIIL; Loghub HDFS_v1 | https://archive.ics.uci.edu/dataset/967 ; https://github.com/logpai/loghub |
| A3 | 7 | Autoencoder anomaly detection; Transformer URL classifier; explanations, calibration, threshold | CIC-IDS2017; PhiUSIIL | as above |
| A4 | 9 | Robustness under bounded perturbations + one mitigation; inference/monitoring prototype; model card | course-provided | — |

Optional for malware projects: EMBER — https://github.com/elastic/ember

Large raw datasets are **not** committed to Git; each folder should contain a download script or instructions instead.
