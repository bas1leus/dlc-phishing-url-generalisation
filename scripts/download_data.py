"""Download PhiUSIIL (UCI id 967) and save URL + label to data/raw/phiusiil_urls.csv.

Manual alternative: download PhiUSIIL_Phishing_URL_Dataset.csv from
https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+website
and run:  python run_experiments.py --data path/to/PhiUSIIL_Phishing_URL_Dataset.csv
"""
from pathlib import Path

import pandas as pd
from ucimlrepo import fetch_ucirepo

out = Path(__file__).resolve().parents[1] / "data" / "raw" / "phiusiil_urls.csv"
ds = fetch_ucirepo(id=967)
df = pd.concat([ds.data.features[["URL"]], ds.data.targets], axis=1)
df.columns = ["URL", "label"]  # original: 1 = legitimate, 0 = phishing
out.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(out, index=False)
print(f"Saved {len(df)} rows to {out}")
print(df["label"].value_counts())
