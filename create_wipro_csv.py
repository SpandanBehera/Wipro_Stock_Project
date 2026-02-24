import yfinance as yf
import pandas as pd

print("Downloading Wipro data...")

wipro = yf.download("WIPRO.NS", start="2024-01-01", end="2024-12-31")

wipro.reset_index(inplace=True)

wipro["Company"] = "Wipro"
wipro["Daily_Return"] = wipro["Close"].pct_change()

wipro = wipro[[
    "Date",
    "Open",
    "High",
    "Low",
    "Close",
    "Volume",
    "Company",
    "Daily_Return"
]]

wipro.dropna(inplace=True)

wipro.to_csv("wipro_cleaned_stock_data.csv", index=False)

print("CSV Created Successfully!")