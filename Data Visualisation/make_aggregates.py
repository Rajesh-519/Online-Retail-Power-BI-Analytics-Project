from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
IN = BASE_DIR / "outputs" / "online_retail_cleaned.csv"
OUT_DIR = BASE_DIR / "outputs"
OUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(IN, parse_dates=["InvoiceDate"])

# Q1: Monthly revenue for 2011
q1 = df[df["InvoiceDate"].dt.year == 2011].copy()
q1["Month"] = q1["InvoiceDate"].dt.to_period("M").astype(str)
q1_monthly = q1.groupby("Month", as_index=False)["Revenue"].sum()
q1_monthly.to_csv(OUT_DIR / "q1_monthly_revenue_2011.csv", index=False)

# Q2: Top 10 countries (exclude UK)
q2 = df[df["Country"].str.strip().str.lower() != "united kingdom"].copy()
q2_agg = q2.groupby("Country", as_index=False).agg(Revenue=("Revenue","sum"), Quantity=("Quantity","sum"))
q2_top10 = q2_agg.sort_values("Revenue", ascending=False).head(10)
q2_top10.to_csv(OUT_DIR / "q2_top10_countries_excl_uk.csv", index=False)

# Q3: Top 10 customers by revenue
q3 = df.dropna(subset=["CustomerID"]).copy()
q3_top10 = q3.groupby("CustomerID", as_index=False)["Revenue"].sum().sort_values("Revenue", ascending=False).head(10)
q3_top10.to_csv(OUT_DIR / "q3_top10_customers_by_revenue.csv", index=False)

# Q4: Country demand (exclude UK)
q4 = df[df["Country"].str.strip().str.lower() != "united kingdom"].copy()
q4_units = q4.groupby("Country", as_index=False)["Quantity"].sum().sort_values("Quantity", ascending=False)
q4_units.to_csv(OUT_DIR / "q4_country_demand_units_excl_uk.csv", index=False)

print("✅ Aggregated CSVs for Q1–Q4 saved in 'outputs' folder")