import sqlite3
import pandas as pd

from quant_extract import fetch_stock_data
from quant_transform import engineer_features

def run_quant_pipeline():
    
    print("⚙️ Initiating Quant Harvester...")
    raw_data = fetch_stock_data()
    print(f"🔍 X-RAY: Raw Data has {len(raw_data)} rows.")
    
    clean_data = engineer_features(raw_data)
    
    # --- ADD THIS X-RAY ---
    print(f"🔍 X-RAY: Clean Data has {len(clean_data)} rows.")
    
    print("🔐 Storing data in quant_vault.db...")
    conn = sqlite3.connect("quant_vault.db")
    clean_data.to_sql("market_data", conn, if_exists="replace", index=False)
    conn.close()
    
    print("📊 Exporting to Quant_Report.xlsx...")
    clean_data.to_excel("Quant_Report.xlsx", index=False)
    
    print("✅ SUCCESS: Quant Pipeline Complete!")

if __name__ == "__main__":
    run_quant_pipeline()
