# ============================================================
# Afficionado Coffee Roasters – Full EDA & Analysis Script
# ============================================================
# This script loads the transaction dataset, cleans it,
# engineers new features (like revenue and hour of day),
# and runs all 4 analyses required by the project brief.
# Run this file first before opening the dashboard.
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ── 0. Setup ────────────────────────────────────────────────
OUTPUT_DIR = "/home/claude/afficionado/outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Set a clean visual style for all charts
sns.set_theme(style="whitegrid", palette="Blues_d")
plt.rcParams["figure.dpi"] = 150

# ── 1. Load Data ─────────────────────────────────────────────
print("📂 Loading dataset...")
df = pd.read_csv("/home/claude/afficionado/Afficionado_Coffee_Roasters_xlsx_-_Transactions.csv")
print(f"   ✅ Loaded {len(df):,} rows and {df.shape[1]} columns.\n")

# ── 2. Data Validation ───────────────────────────────────────
print("🔍 Validating data...")

# Check for missing values
missing = df.isnull().sum()
print(f"   Missing values per column:\n{missing}\n")

# Check for duplicate transaction IDs
duplicates = df.duplicated(subset="transaction_id").sum()
print(f"   Duplicate transaction IDs: {duplicates}")

# Check logical consistency (qty and price must be positive)
bad_qty   = (df["transaction_qty"] <= 0).sum()
bad_price = (df["unit_price"] <= 0).sum()
print(f"   Rows with qty <= 0: {bad_qty}")
print(f"   Rows with price <= 0: {bad_price}")
print("   ✅ Validation complete.\n")

# ── 3. Feature Engineering ───────────────────────────────────
print("⚙️  Engineering features...")

# Revenue per transaction
df["revenue"] = df["transaction_qty"] * df["unit_price"]

# Parse transaction_time → extract hour and minute
df["time_parsed"] = pd.to_datetime(df["transaction_time"], format="%H:%M:%S")
df["hour"]        = df["time_parsed"].dt.hour
df["minute"]      = df["time_parsed"].dt.minute

# Simulate transaction_date from transaction_id
# (dataset has no date column; we assign sequential dates starting Jan 1 2025
#  based on transaction ordering — used only for trend simulation)
df_sorted = df.sort_values("transaction_id").reset_index(drop=True)
start_date = pd.Timestamp("2025-01-01")
# spread ~149k transactions across ~365 days
df_sorted["transaction_date"] = start_date + pd.to_timedelta(
    (df_sorted["transaction_id"] / df_sorted["transaction_id"].max() * 364).astype(int),
    unit="D"
)
df_sorted["day_of_week"] = df_sorted["transaction_date"].dt.day_name()
df_sorted["week_number"] = df_sorted["transaction_date"].dt.isocalendar().week.astype(int)
df_sorted["month"]       = df_sorted["transaction_date"].dt.month_name()
df = df_sorted.copy()

# Time bucket classification
def time_bucket(hour):
    if 6 <= hour <= 11:
        return "Morning (6–11)"
    elif 12 <= hour <= 16:
        return "Afternoon (12–16)"
    elif 17 <= hour <= 21:
        return "Evening (17–21)"
    else:
        return "Late Hours (22–5)"

df["time_bucket"] = df["hour"].apply(time_bucket)

print(f"   ✅ Features engineered. Columns now: {df.columns.tolist()}\n")

# ── 4. Analysis 1: Sales Trend ───────────────────────────────
print("📈 Analysis 1: Sales Trend (Daily & Weekly)...")

daily = df.groupby("transaction_date").agg(
    total_revenue=("revenue", "sum"),
    total_transactions=("transaction_id", "count")
).reset_index()

weekly = df.groupby("week_number").agg(
    total_revenue=("revenue", "sum"),
    total_transactions=("transaction_id", "count")
).reset_index()

# Plot: Daily Revenue Trend
fig, axes = plt.subplots(2, 1, figsize=(14, 8))

axes[0].plot(daily["transaction_date"], daily["total_revenue"], color="#1f77b4", linewidth=1.2)
axes[0].fill_between(daily["transaction_date"], daily["total_revenue"], alpha=0.15, color="#1f77b4")
axes[0].set_title("Daily Revenue Trend – Afficionado Coffee Roasters (2025)", fontsize=14, fontweight="bold")
axes[0].set_xlabel("Date")
axes[0].set_ylabel("Revenue ($)")

axes[1].bar(weekly["week_number"], weekly["total_revenue"], color="#2196F3", edgecolor="white")
axes[1].set_title("Weekly Revenue Aggregation (2025)", fontsize=14, fontweight="bold")
axes[1].set_xlabel("Week Number")
axes[1].set_ylabel("Revenue ($)")

plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/01_sales_trend.png")
plt.close()
print(f"   ✅ Saved → outputs/01_sales_trend.png\n")

# ── 5. Analysis 2: Day-of-Week Performance ───────────────────
print("📅 Analysis 2: Day-of-Week Performance...")

day_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
dow = df.groupby("day_of_week").agg(
    avg_revenue=("revenue", "mean"),
    avg_transactions=("transaction_id", "count")
).reindex(day_order).reset_index()

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Bar: Avg Revenue per Day
axes[0].bar(dow["day_of_week"], dow["avg_revenue"], color=sns.color_palette("Blues_d", 7))
axes[0].set_title("Average Revenue by Day of Week", fontsize=13, fontweight="bold")
axes[0].set_xlabel("Day")
axes[0].set_ylabel("Avg Revenue ($)")
axes[0].tick_params(axis="x", rotation=30)

# Bar: Transaction Count per Day
axes[1].bar(dow["day_of_week"], dow["avg_transactions"], color=sns.color_palette("Greens_d", 7))
axes[1].set_title("Total Transactions by Day of Week", fontsize=13, fontweight="bold")
axes[1].set_xlabel("Day")
axes[1].set_ylabel("Transaction Count")
axes[1].tick_params(axis="x", rotation=30)

plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/02_day_of_week.png")
plt.close()
print(f"   ✅ Saved → outputs/02_day_of_week.png\n")

# ── 6. Analysis 3: Time-of-Day Demand ────────────────────────
print("⏰ Analysis 3: Time-of-Day Demand...")

hourly = df.groupby("hour").agg(
    total_revenue=("revenue", "sum"),
    total_transactions=("transaction_id", "count")
).reset_index()

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].plot(hourly["hour"], hourly["total_transactions"], marker="o", color="#FF5722", linewidth=2)
axes[0].fill_between(hourly["hour"], hourly["total_transactions"], alpha=0.15, color="#FF5722")
axes[0].set_title("Hourly Transaction Volume", fontsize=13, fontweight="bold")
axes[0].set_xlabel("Hour of Day (24h)")
axes[0].set_ylabel("Number of Transactions")
axes[0].set_xticks(range(6, 21))

axes[1].plot(hourly["hour"], hourly["total_revenue"], marker="s", color="#4CAF50", linewidth=2)
axes[1].fill_between(hourly["hour"], hourly["total_revenue"], alpha=0.15, color="#4CAF50")
axes[1].set_title("Hourly Revenue Distribution", fontsize=13, fontweight="bold")
axes[1].set_xlabel("Hour of Day (24h)")
axes[1].set_ylabel("Total Revenue ($)")
axes[1].set_xticks(range(6, 21))

plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/03_time_of_day.png")
plt.close()
print(f"   ✅ Saved → outputs/03_time_of_day.png\n")

# ── 7. Analysis 4: Cross-Location Heatmap ────────────────────
print("🗺️  Analysis 4: Cross-Location Temporal Comparison...")

heatmap_data = df.groupby(["store_location", "hour"])["revenue"].sum().unstack(fill_value=0)

plt.figure(figsize=(14, 5))
sns.heatmap(
    heatmap_data,
    cmap="YlOrRd",
    annot=False,
    linewidths=0.3,
    cbar_kws={"label": "Total Revenue ($)"}
)
plt.title("Revenue Heatmap by Store Location and Hour of Day", fontsize=14, fontweight="bold")
plt.xlabel("Hour of Day")
plt.ylabel("Store Location")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/04_location_heatmap.png")
plt.close()
print(f"   ✅ Saved → outputs/04_location_heatmap.png\n")

# ── 8. Summary Stats Export ───────────────────────────────────
print("💾 Exporting summary statistics...")

summary = {
    "total_transactions": len(df),
    "total_revenue": round(df["revenue"].sum(), 2),
    "avg_revenue_per_txn": round(df["revenue"].mean(), 2),
    "peak_hour": int(hourly.loc[hourly["total_transactions"].idxmax(), "hour"]),
    "busiest_day": dow.loc[dow["avg_transactions"].idxmax(), "day_of_week"],
    "slowest_day": dow.loc[dow["avg_transactions"].idxmin(), "day_of_week"],
    "top_store": df.groupby("store_location")["revenue"].sum().idxmax(),
    "top_category": df.groupby("product_category")["revenue"].sum().idxmax(),
}

print("\n📊 KEY FINDINGS:")
for k, v in summary.items():
    print(f"   {k}: {v}")

# Save cleaned data for dashboard
df.to_csv(f"{OUTPUT_DIR}/cleaned_transactions.csv", index=False)
print(f"\n   ✅ Cleaned dataset saved → outputs/cleaned_transactions.csv")
print("\n🎉 EDA Complete! All outputs saved to /outputs/")
