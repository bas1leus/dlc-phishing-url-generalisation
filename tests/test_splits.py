import pandas as pd

from src.data import leakage_report, make_split, registered_domain


def toy():
    urls = [f"http://{s}.site{i}.com/p{j}" for i in range(40) for j, s in enumerate(["a", "b", "c"])]
    return pd.DataFrame({"url": urls, "y": [i % 2 for i in range(40) for _ in range(3)],
                         "domain": [registered_domain(u) for u in urls]})


def test_registered_domain():
    assert registered_domain("https://login.paypal.com.evil.co.uk/x") == "evil.co.uk"


def test_domain_split_has_no_shared_domains():
    df = toy()
    rep = leakage_report(df, make_split(df, "domain"))
    assert rep["shared_domains"] == 0 and rep["shared_urls"] == 0


def test_splits_are_disjoint_and_complete():
    df = toy()
    for kind in ("random", "domain"):
        s = make_split(df, kind)
        all_idx = set(s["train"]) | set(s["val"]) | set(s["test"])
        assert len(all_idx) == len(df) == len(s["train"]) + len(s["val"]) + len(s["test"])
