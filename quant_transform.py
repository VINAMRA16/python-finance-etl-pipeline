import pandas as pd 

def engineer_features(df):

    df["Date"] = pd.to_datetime(df["Date"]).dt.tz_localize(None)
    
    # 1. Sort by Ticker and Date
    df = df.sort_values(by=["Ticker", "Date"])


    df['Close'] = df['Close'].round(2)

    df["7_Day_MA"] = df.groupby("Ticker")["Close"].transform(lambda x: x.rolling(window=7).mean()).round(2)

    df["Daily_Return_%"] = df.groupby("Ticker")["Close"].pct_change() * 100
    df['Daily_Return_%'] = df['Daily_Return_%'].round(2)

    df = df.dropna()
    
    return df
