import yfinance as yf
import pandas as pd 

def fetch_stock_data():
    print("📈 Initiating Quant Harvester...")

    tickers = ["AAPL", "TSLA", "NVDA"]
    all_data = []

    for ticker in tickers:
        print(f"Downloading {ticker}...")

        df = yf.Ticker(ticker).history(period="5y")
        df["Ticker"] = ticker
        df.reset_index(inplace=True)
        all_data.append(df)

    print("🧬 Fusing financial data...")
    master_df = pd.concat(all_data)

    return master_df
