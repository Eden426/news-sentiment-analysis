from pathlib import Path
import pandas as pd


def load_csv(path):
    """
    Load a CSV file into a pandas DataFrame.
    """
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    return pd.read_csv(path)


def clean_news_data(df):
    """
    Clean the financial news dataset.

    Expected columns:
    - headline
    - publisher
    - date
    - stock
    """
    df = df.copy()

    # Standardize column names
    df.columns = df.columns.str.strip().str.lower()

    required_columns = ["headline", "publisher", "date", "stock"]
    missing_columns = [col for col in required_columns if col not in df.columns]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    # Remove duplicates and important missing values
    df = df.drop_duplicates()
    df = df.dropna(subset=["headline", "date", "stock"])

    # Clean text columns
    df["headline"] = df["headline"].astype(str).str.strip()
    df["publisher"] = df["publisher"].astype(str).str.strip()
    df["stock"] = df["stock"].astype(str).str.upper().str.strip()

    # Convert date
    df["date"] = pd.to_datetime(df["date"], errors="coerce", utc=True)
    df = df.dropna(subset=["date"])

    # Feature engineering
    df["publish_date"] = df["date"].dt.date
    df["publish_hour"] = df["date"].dt.hour
    df["headline_length"] = df["headline"].str.len()
    df["headline_word_count"] = df["headline"].str.split().str.len()

    return df


def clean_stock_data(df):
    """
    Clean historical stock price data.

    Expected columns:
    - Date
    - Open
    - High
    - Low
    - Close
    - Adj Close
    - Volume
    """
    df = df.copy()

    # Standardize column names
    df.columns = df.columns.str.strip()

    if "Date" not in df.columns:
        raise ValueError("Stock dataset must contain a Date column.")

    # Convert date and sort
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"])
    df = df.sort_values("Date")

    # Convert numeric columns
    numeric_columns = ["Open", "High", "Low", "Close", "Adj Close", "Volume"]

    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.drop_duplicates()
    df = df.dropna(subset=["Open", "High", "Low", "Close", "Volume"])

    return df