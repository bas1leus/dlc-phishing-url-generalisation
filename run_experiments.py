"""Main experiment: random split vs domain split, TF-IDF baseline vs char-CNN.

Examples
  python run_experiments.py --models tfidf --sample 30000          # quick check
  python run_experiments.py                                         # full run, 3 seeds
  python run_experiments.py --models cnn --max-len 64 --tag len64   # ablation
"""
import argparse
import json
import time

import numpy as np
import pandas as pd

from src.data import DEFAULT_CSV, ROOT, leakage_report, load_data, make_split
from src.metrics import evaluate, pick_threshold
from src.robustness import PERTURBATIONS, perturb

RES = ROOT / "results"


def get_model(name, urls_tr, y_tr, urls_va, y_va, seed, args):
    """Train a model and return a function url_list -> phishing probability."""
    if name == "tfidf":
        from src.baselines import predict_tfidf, train_tfidf
        m = train_tfidf(urls_tr, y_tr, seed=seed)
        return lambda urls: predict_tfidf(m, urls)
    if name == "cnn":
        from src.cnn import CharVocab, predict_cnn, train_cnn
        vocab = CharVocab(urls_tr)
        enc = lambda urls: vocab.encode(urls, args.max_len)
        m = train_cnn(enc(urls_tr), y_tr, enc(urls_va), y_va, len(vocab),
                      seed=seed, epochs=args.epochs)
        return lambda urls: predict_cnn(m, enc(urls))
    raise ValueError(name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=str(DEFAULT_CSV))
    ap.add_argument("--splits", nargs="+", default=["random", "domain"])
    ap.add_argument("--models", nargs="+", default=["tfidf", "cnn"])
    ap.add_argument("--seeds", nargs="+", type=int, default=[0, 1, 2])
    ap.add_argument("--max-len", type=int, default=128)
    ap.add_argument("--epochs", type=int, default=6)
    ap.add_argument("--sample", type=int, default=None, help="subsample N URLs for a fast run")
    ap.add_argument("--tag", default="main")
    args = ap.parse_args()

    RES.mkdir(exist_ok=True)
    df = load_data(args.data, sample=args.sample)
    print(f"Loaded {len(df)} unique URLs, phishing rate {df['y'].mean():.3f}")
    rows, rob_rows, leak = [], [], {}

    for kind in args.splits:
        split = make_split(df, kind)
        leak[kind] = leakage_report(df, split)
        print(f"\n=== split={kind} ===\n{json.dumps(leak[kind], indent=2)}")
        (ROOT / "data" / "splits").mkdir(parents=True, exist_ok=True)
        pd.DataFrame({"url": df["url"], "split": "train"}).assign(
            split=lambda d: np.select(
                [d.index.isin(split["val"]), d.index.isin(split["test"])], ["val", "test"], "train")
        ).to_csv(ROOT / "data" / "splits" / f"{kind}.csv", index=False)

        tr, va, te = (df.iloc[split[s]] for s in ("train", "val", "test"))
        u_tr, u_va, u_te = tr["url"].tolist(), va["url"].tolist(), te["url"].tolist()
        y_tr, y_va, y_te = tr["y"].values, va["y"].values, te["y"].values

        for name in args.models:
            seeds = args.seeds if name == "cnn" else args.seeds[:1]  # TF-IDF+LR is deterministic
            for seed in seeds:
                print(f"\n-> {name}, seed {seed}")
                t0 = time.time()
                predict = get_model(name, u_tr, y_tr, u_va, y_va, seed, args)
                train_s = time.time() - t0
                thr = pick_threshold(y_va, predict(u_va))
                t0 = time.time()
                p_te = predict(u_te)
                infer_ms = (time.time() - t0) / len(u_te) * 1000 * 1000  # ms per 1000 URLs
                m = evaluate(y_te, p_te, thr)
                rows.append({"tag": args.tag, "split": kind, "model": name, "seed": seed,
                             "max_len": args.max_len if name == "cnn" else None,
                             **m, "train_s": train_s, "infer_ms_per_1k": infer_ms})
                print({k: round(v, 4) for k, v in m.items()})

                # error analysis: save misclassified test URLs
                err = te.assign(p=p_te, pred=(p_te >= thr).astype(int))
                err = err[err["pred"] != err["y"]].sort_values("p")
                err.to_csv(RES / f"errors_{args.tag}_{kind}_{name}_s{seed}.csv", index=False)

                # robustness: recall on perturbed phishing URLs, same threshold
                phish = te[te["y"] == 1]["url"].tolist()
                base_rec = float((predict(phish) >= thr).mean())
                for pname in PERTURBATIONS:
                    rec = float((predict(perturb(phish, pname, seed)) >= thr).mean())
                    rob_rows.append({"tag": args.tag, "split": kind, "model": name, "seed": seed,
                                     "perturbation": pname, "recall_clean": base_rec,
                                     "recall_perturbed": rec, "drop": base_rec - rec})

    res = pd.DataFrame(rows)
    res.to_csv(RES / f"results_{args.tag}.csv", index=False)
    pd.DataFrame(rob_rows).to_csv(RES / f"robustness_{args.tag}.csv", index=False)
    (RES / f"leakage_{args.tag}.json").write_text(json.dumps(leak, indent=2))
    cols = ["pr_auc", "f1", "precision", "recall", "fpr", "train_s", "infer_ms_per_1k"]
    summary = res.groupby(["split", "model"])[cols].agg(["mean", "std"]).round(4)
    summary.to_csv(RES / f"summary_{args.tag}.csv")
    print("\n=== SUMMARY (mean, std over seeds) ===")
    print(summary.to_string())


if __name__ == "__main__":
    main()
