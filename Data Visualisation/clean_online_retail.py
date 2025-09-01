import pandas as pd
from pathlib import Path

# Folder where this script lives
BASE_DIR = Path(__file__).resolve().parent

IN = BASE_DIR / "Online Retail Data Set.xlsx"   # dataset is in the same folder as script
OUT_DIR = BASE_DIR / "outputs"
OUT_DIR.mkdir(exist_ok=True)

# Read file
df = pd.read_excel(
    IN, sheet_name=0, engine="openpyxl",
    dtype={"InvoiceNo":str,"StockCode":str,"Description":str,"Quantity":float,
           "UnitPrice":float,"CustomerID":float,"Country":str},
    parse_dates=["InvoiceDate"]
)

# Clean: keep only Quantity >=1 and UnitPrice >=0
df = df[(df["Quantity"] >= 1) & (df["UnitPrice"] >= 0)].copy()

# Add Revenue, Year, Month
df["Revenue"] = df["Quantity"] * df["UnitPrice"]
df["Year"]    = df["InvoiceDate"].dt.year
df["Month"]   = df["InvoiceDate"].dt.to_period("M").astype(str)

# Save cleaned data
df.to_csv(OUT_DIR / "online_retail_cleaned.csv", index=False)
with pd.ExcelWriter(OUT_DIR / "online_retail_cleaned.xlsx", engine="xlsxwriter") as w:
    df.to_excel(w, sheet_name="CleanedData", index=False)

print("✅ Cleaned data saved in 'outputs' folder")