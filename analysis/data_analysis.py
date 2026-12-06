
import pandas as pd
import numpy as np
from pathlib import Path

DATA_FOLDER = Path(__file__).resolve().parent.parent / "data"


def load_dataset(filename="block_0.csv"):
    file_path = DATA_FOLDER / filename
    df = pd.read_csv(file_path)
    return df


def clean_dataset(df):
    df = df.copy()

    df["tstp"] = pd.to_datetime(df["tstp"], errors="coerce")
    df["energy(kWh/hh)"] = pd.to_numeric(
        df["energy(kWh/hh)"], errors="coerce"
    )

    df = df.dropna(subset=["LCLid", "tstp", "energy(kWh/hh)"])
    df = df.drop_duplicates()
    df = df.sort_values("tstp")

    return df


def get_dataset_info(df):
    return {
        "rows": len(df),
        "columns": len(df.columns),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicates": int(df.duplicated().sum()),
        "meters": int(df["LCLid"].nunique())
    }


def get_statistics(df, column="energy(kWh/hh)"):
    values = df[column].dropna()

    return {
        "count": int(values.count()),
        "mean": float(values.mean()),
        "median": float(values.median()),
        "std": float(values.std()),
        "variance": float(values.var()),
        "minimum": float(values.min()),
        "maximum": float(values.max()),
        "skewness": float(values.skew())
    }


def get_outliers(df, column="energy(kWh/hh)"):
    values = df[column].dropna()

    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    iqr = q3 - q1

    lower = q1 - (1.5 * iqr)
    upper = q3 + (1.5 * iqr)

    return df[(df[column] < lower) | (df[column] > upper)]


def get_daily_consumption(df):
    daily = df.set_index("tstp").resample("D")[
        "energy(kWh/hh)"
    ].sum()

    return daily.reset_index()


def get_meter_comparison(df):
    return df.groupby("LCLid")["energy(kWh/hh)"].agg(
        ["count", "mean", "median", "sum"]
    ).reset_index()


def get_monthly_consumption(df):
    monthly = df.set_index("tstp").resample("ME")[
        "energy(kWh/hh)"
    ].sum()

    return monthly.reset_index()
