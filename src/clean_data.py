import pandas as pd
from pathlib import Path

def clean_dataset(raw_path: str, processed_path: str) -> pd.DataFrame:
    df = pd.read_csv(raw_path)
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    df["order_date"] = pd.to_datetime(df["order_date"], format="mixed", errors="coerce")
    df["revenue"] = pd.to_numeric(df["revenue"], errors="coerce")
    df = df.drop_duplicates(subset=["order_id"], keep="last")
    df["region"] = df["region"].fillna("Unknown").str.strip().str.title()
    df["product"] = df["product"].fillna("Unspecified").str.strip().str.title()
    df["revenue"] = df["revenue"].fillna(df["revenue"].median())
    df = df.dropna(subset=["order_date"])

    Path(processed_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(processed_path, index=False)
    return df
