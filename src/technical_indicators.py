def add_moving_averages(df, windows=(20, 50)):
    """
    Add Simple Moving Average and Exponential Moving Average.
    """
    df = df.copy()

    for window in windows:
        df[f"SMA_{window}"] = df["Close"].rolling(window=window).mean()
        df[f"EMA_{window}"] = df["Close"].ewm(span=window, adjust=False).mean()

    return df


def add_rsi(df, window=14):
    """
    Calculate Relative Strength Index manually.
    """
    df = df.copy()

    delta = df["Close"].diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(window=window).mean()
    avg_loss = loss.rolling(window=window).mean()

    rs = avg_gain / avg_loss

    df[f"RSI_{window}"] = 100 - (100 / (1 + rs))

    return df


def add_macd(df):
    """
    Calculate MACD indicator manually.
    """
    df = df.copy()

    ema_12 = df["Close"].ewm(span=12, adjust=False).mean()
    ema_26 = df["Close"].ewm(span=26, adjust=False).mean()

    df["MACD"] = ema_12 - ema_26
    df["MACD_signal"] = df["MACD"].ewm(span=9, adjust=False).mean()
    df["MACD_hist"] = df["MACD"] - df["MACD_signal"]

    return df


def add_daily_return(df):
    """
    Calculate daily percentage return.
    """
    df = df.copy()

    if "Adj Close" in df.columns:
        df["daily_return"] = df["Adj Close"].pct_change() * 100
    else:
        df["daily_return"] = df["Close"].pct_change() * 100

    return df