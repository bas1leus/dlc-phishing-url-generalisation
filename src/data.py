"""Loading PhiUSIIL and building leakage-free splits.

Label convention used everywhere in this repo: y = 1 -> phishing, y = 0 -> legitimate.
(The original dataset uses label 1 = legitimate, 0 = phishing, so we invert it.)
"""
from pathlib import Path

import numpy as np
import pandas as pd
import tldextract
from sklearn.model_selection import GroupShuffleSplit, train_test_split

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CSV = ROOT / "data" / "raw" / "phiusiil_urls.csv"
SPLIT_SEED = 42  # the split is fixed; model seeds only change initialisation

# offline extractor: uses the public-suffix snapshot bundled with tldextract
_extract = tldextract.TLDExtract(suffix_list_urls=())


def registered_domain(url: str) -> str:
    """'https://login.paypal.com.evil.ru/x' -> 'evil.ru'."""
    ext = _extract(url)
    return f"{ext.domain}.{ext.suffix}".lower() if ext.suffix else ext.domain.lower()


def load_data(path=DEFAULT_CSV, sample=None, seed=SPLIT_SEED) -> pd.DataFrame:
    df = pd.read_csv(path, usecols=["URL", "label"])
    df["url"] = df["URL"].astype(str).str.strip()
    df["y"] = 1 - df["label"].astype(int)  # phishing = positive class
    df = df[["url", "y"]]
    # drop exact duplicates; drop URLs that appear with both labels
    df = df.drop_duplicates()
    df = df[~df["url"].duplicated(keep=False)].reset_index(drop=True)
    df["domain"] = df["url"].map(registered_domain)
    if sample and sample < len(df):
        df, _ = train_test_split(df, train_size=sample, stratify=df["y"], random_state=seed)
        df = df.reset_index(drop=True)
    return df


def make_split(df: pd.DataFrame, kind: str, seed=SPLIT_SEED, val=0.15, test=0.15) -> dict:
    """Return {'train','val','test'} -> index arrays.

    kind='random': stratified random split (the usual, optimistic setting).
    kind='domain': all URLs of one registered domain go to exactly one split,
                   so the test set contains only unseen domains.
    """
    idx = np.arange(len(df))
    if kind == "random":
        tr, rest = train_test_split(idx, test_size=val + test, stratify=df["y"], random_state=seed)
        va, te = train_test_split(rest, test_size=test / (val + test),
                                  stratify=df["y"].iloc[rest], random_state=seed)
    elif kind == "domain":
        g = df["domain"].values
        gss = GroupShuffleSplit(n_splits=1, test_size=val + test, random_state=seed)
        tr, rest = next(gss.split(idx, groups=g))
        gss2 = GroupShuffleSplit(n_splits=1, test_size=test / (val + test), random_state=seed)
        va_r, te_r = next(gss2.split(rest, groups=g[rest]))
        va, te = rest[va_r], rest[te_r]
    else:
        raise ValueError(f"unknown split kind: {kind}")
    return {"train": np.sort(tr), "val": np.sort(va), "test": np.sort(te)}


def leakage_report(df: pd.DataFrame, split: dict) -> dict:
    """How many URLs / domains are shared between train and test."""
    tr, te = df.iloc[split["train"]], df.iloc[split["test"]]
    shared_dom = set(tr["domain"]) & set(te["domain"])
    return {
        "n_train": len(tr), "n_val": len(split["val"]), "n_test": len(te),
        "phish_rate_train": round(tr["y"].mean(), 4), "phish_rate_test": round(te["y"].mean(), 4),
        "shared_urls": len(set(tr["url"]) & set(te["url"])),
        "shared_domains": len(shared_dom),
        "test_urls_with_seen_domain": int(te["domain"].isin(shared_dom).sum()),
    }
