"""
Data Preprocessing & Feature Engineering Compatibility Layer
Maintains full compatibility with existing code while leveraging the
high-performance enterprise pipeline in src/feature_engineering.py.
"""
import os
import joblib
import numpy as np
import pandas as pd
from pathlib import Path
from src.config import MODEL_DIR, SALES_DATA_PATH, LEGACY_SALES_PATH
from src.feature_engineering import (
    prepare_feature_matrix,
    extract_temporal_features,
    ALL_FEATURE_COLUMNS
)

def load_data(file_or_path="dataset/sales.csv"):
    """
    Loads sales data from a file, directory, or uploaded file handle.
    """
    if isinstance(file_or_path, list):
        dfs = []
        for f in file_or_path:
            if hasattr(f, "seek"):
                f.seek(0)
            dfs.append(pd.read_csv(f))
        df = pd.concat(dfs, ignore_index=True) if dfs else pd.DataFrame()
    elif isinstance(file_or_path, str) and os.path.isdir(file_or_path):
        import glob
        csv_files = glob.glob(os.path.join(file_or_path, "*.csv"))
        if not csv_files:
            raise FileNotFoundError(f"No CSV files found in {file_or_path}")
        dfs = [pd.read_csv(f) for f in csv_files]
        df = pd.concat(dfs, ignore_index=True)
    else:
        if hasattr(file_or_path, "seek"):
            file_or_path.seek(0)
            df = pd.read_csv(file_or_path)
        else:
            path_obj = Path(file_or_path)
            if not path_obj.exists() and SALES_DATA_PATH.exists():
                df = pd.read_csv(SALES_DATA_PATH)
            else:
                df = pd.read_csv(file_or_path)

    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"])
        df = df.sort_values(by="Date").reset_index(drop=True)
        df = df.dropna(subset=["Date", "Sales"] if "Sales" in df.columns else ["Date"])

        if "Month" not in df.columns:
            df["Month"] = df["Date"].dt.month
        if "Year" not in df.columns:
            df["Year"] = df["Date"].dt.year
        if "Quarter" not in df.columns:
            df["Quarter"] = df["Date"].dt.quarter

    return df


def extract_date_features(date_val):
    """
    Extracts numerical and cyclical temporal features from a single datetime.
    """
    dt = pd.to_datetime(date_val)
    month = dt.month
    day_of_week = dt.weekday()
    day_of_year = dt.timetuple().tm_yday
    
    sin_month = np.sin(2 * np.pi * month / 12.0)
    cos_month = np.cos(2 * np.pi * month / 12.0)
    sin_dow = np.sin(2 * np.pi * day_of_week / 7.0)
    cos_dow = np.cos(2 * np.pi * day_of_week / 7.0)
    
    return {
        "Year": dt.year,
        "Month": month,
        "Day": dt.day,
        "DayOfWeek": day_of_week,
        "Quarter": (month - 1) // 3 + 1,
        "Weekend_Flag": 1 if day_of_week in [5, 6] else 0,
        "Sin_Month": sin_month,
        "Cos_Month": cos_month,
        "Sin_DayOfWeek": sin_dow,
        "Cos_DayOfWeek": cos_dow,
        "DayOfYear": day_of_year
    }


def prepare_features(df, is_training=True):
    """
    Wraps enterprise feature extraction for compatibility.
    """
    return prepare_feature_matrix(df, is_training=is_training, target_col="Sales")
