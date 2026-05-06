# ============================================================
# RETAIL SALES PERFORMANCE ANALYSIS
# Author: Vikas Mandal
# Dataset: Superstore Sales Dataset
# Libraries: Pandas, Matplotlib, Seaborn, SQLite3
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import sqlite3
import os

# ── Settings ────────────────────────────────────────────────
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams.update({"figure.dpi": 150, "font.size": 10})
OUTPUT_DIR = "charts"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ============================================================
# STEP 1 — Load Dataset
# ============================================================
# Change this path if your file is named differently
df = pd.read_csv("superstore_analytics_output/superstore_cleaned_complete.csv", encoding="latin-1")

# Standardize column names (lowercase, replace spaces with _)
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_").str.replace("-", "_")

# Parse dates
df["order_date"] = pd.to_datetime(df["order_date"])
df["ship_date"]  = pd.to_datetime(df["ship_date"])
df["month"]      = df["order_date"].dt.to_period("M").astype(str)
df["year"]       = df["order_date"].dt.year

print("✅ Dataset loaded:", df.shape[0], "rows,", df.shape[1], "columns")
print(df.head(2))

# ============================================================
# STEP 2 — Load into SQLite & Run Queries
# ============================================================
conn = sqlite3.connect(":memory:")
df.to_sql("superstore", conn, if_exists="replace", index=False)
print("\n✅ Data loaded into SQLite successfully")

def run_query(sql):
    return pd.read_sql_query(sql, conn)

# Quick KPI Overview
kpi = run_query("""
    SELECT
        COUNT(DISTINCT order_id)                         AS total_orders,
        ROUND(SUM(sales), 2)                             AS total_revenue,
        ROUND(SUM(profit), 2)                            AS total_profit,
        ROUND((SUM(profit)/SUM(sales))*100, 2)           AS profit_margin_pct
    FROM superstore
""")
print("\n📊 KPI Summary:")
print(kpi.to_string(index=False))

# ============================================================
# STEP 3 — Charts
# ============================================================

# ── Chart 1: Monthly Sales Trend ────────────────────────────
monthly = run_query("""
    SELECT month, ROUND(SUM(sales),2) AS monthly_sales
    FROM superstore GROUP BY month ORDER BY month
""")
fig, ax = plt.subplots(figsize=(14, 5))
ax.plot(monthly["month"], monthly["monthly_sales"], marker="o", color="#2196F3", linewidth=2)
ax.fill_between(monthly["month"], monthly["monthly_sales"], alpha=0.15, color="#2196F3")
ax.set_title("Monthly Sales Trend", fontsize=14, fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Total Sales ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/01_monthly_sales_trend.png")
plt.close()
print("✅ Chart 1 saved: Monthly Sales Trend")

# ── Chart 2: Sales & Profit by Region ───────────────────────
region = run_query("""
    SELECT region,
           ROUND(SUM(sales),2)  AS total_sales,
           ROUND(SUM(profit),2) AS total_profit
    FROM superstore GROUP BY region ORDER BY total_sales DESC
""")
x = range(len(region))
width = 0.35
fig, ax = plt.subplots(figsize=(8, 5))
ax.bar([i - width/2 for i in x], region["total_sales"],  width, label="Sales",  color="#42A5F5")
ax.bar([i + width/2 for i in x], region["total_profit"], width, label="Profit", color="#66BB6A")
ax.set_xticks(list(x))
ax.set_xticklabels(region["region"])
ax.set_title("Sales & Profit by Region", fontsize=14, fontweight="bold")
ax.set_ylabel("Amount ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.legend()
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/02_sales_profit_by_region.png")
plt.close()
print("✅ Chart 2 saved: Sales & Profit by Region")

# ── Chart 3: Sales by Category (Pie) ────────────────────────
category = run_query("""
    SELECT category, ROUND(SUM(sales),2) AS total_sales
    FROM superstore GROUP BY category ORDER BY total_sales DESC
""")
fig, ax = plt.subplots(figsize=(6, 6))
colors = ["#42A5F5", "#66BB6A", "#FFA726"]
wedges, texts, autotexts = ax.pie(
    category["total_sales"],
    labels=category["category"],
    autopct="%1.1f%%",
    colors=colors,
    startangle=140,
    pctdistance=0.8
)
ax.set_title("Sales Distribution by Category", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/03_sales_by_category_pie.png")
plt.close()
print("✅ Chart 3 saved: Sales by Category")

# ── Chart 4: Top 10 Sub-Categories by Sales ─────────────────
subcat = run_query("""
    SELECT sub_category, ROUND(SUM(sales),2) AS total_sales
    FROM superstore GROUP BY sub_category ORDER BY total_sales DESC LIMIT 10
""")
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.barh(subcat["sub_category"][::-1], subcat["total_sales"][::-1], color="#5C6BC0")
ax.set_title("Top 10 Sub-Categories by Sales", fontsize=14, fontweight="bold")
ax.set_xlabel("Total Sales ($)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
for bar in bars:
    ax.text(bar.get_width() + 1000, bar.get_y() + bar.get_height()/2,
            f"${bar.get_width():,.0f}", va="center", fontsize=8)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/04_top10_subcategories.png")
plt.close()
print("✅ Chart 4 saved: Top 10 Sub-Categories")

# ── Chart 5: Discount vs Profit (Scatter) ───────────────────
fig, ax = plt.subplots(figsize=(8, 5))
scatter = ax.scatter(
    df["discount"], df["profit"],
    alpha=0.4, c=df["profit"], cmap="RdYlGn", edgecolors="none", s=15
)
plt.colorbar(scatter, ax=ax, label="Profit ($)")
ax.axhline(0, color="red", linewidth=1, linestyle="--", label="Break-even")
ax.set_title("Impact of Discount on Profit", fontsize=14, fontweight="bold")
ax.set_xlabel("Discount Rate")
ax.set_ylabel("Profit ($)")
ax.legend()
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/05_discount_vs_profit.png")
plt.close()
print("✅ Chart 5 saved: Discount vs Profit")

# ── Chart 6: Customer Segment Sales ─────────────────────────
segment = run_query("""
    SELECT segment,
           ROUND(SUM(sales),2)  AS total_sales,
           ROUND(SUM(profit),2) AS total_profit
    FROM superstore GROUP BY segment ORDER BY total_sales DESC
""")
fig, ax = plt.subplots(figsize=(7, 5))
x = range(len(segment))
ax.bar([i - 0.2 for i in x], segment["total_sales"],  0.4, label="Sales",  color="#42A5F5")
ax.bar([i + 0.2 for i in x], segment["total_profit"], 0.4, label="Profit", color="#66BB6A")
ax.set_xticks(list(x))
ax.set_xticklabels(segment["segment"])
ax.set_title("Sales & Profit by Customer Segment", fontsize=14, fontweight="bold")
ax.set_ylabel("Amount ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.legend()
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/06_customer_segment.png")
plt.close()
print("✅ Chart 6 saved: Customer Segments")

# ── Chart 7: Year-over-Year Growth ──────────────────────────
yoy = run_query("""
    SELECT year, ROUND(SUM(sales),2) AS total_sales,
           ROUND(SUM(profit),2) AS total_profit
    FROM superstore GROUP BY year ORDER BY year
""")
fig, ax = plt.subplots(figsize=(7, 5))
ax.plot(yoy["year"], yoy["total_sales"],  marker="o", label="Sales",  color="#2196F3", linewidth=2)
ax.plot(yoy["year"], yoy["total_profit"], marker="s", label="Profit", color="#4CAF50", linewidth=2)
ax.set_title("Year-over-Year Sales & Profit Growth", fontsize=14, fontweight="bold")
ax.set_xlabel("Year")
ax.set_ylabel("Amount ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.legend()
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/07_yoy_growth.png")
plt.close()
print("✅ Chart 7 saved: Year-over-Year Growth")

# ── Chart 8: Profit Heatmap by Category & Region ────────────
pivot = df.pivot_table(values="profit", index="category", columns="region", aggfunc="sum")
fig, ax = plt.subplots(figsize=(8, 4))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="RdYlGn", linewidths=0.5, ax=ax)
ax.set_title("Profit Heatmap: Category × Region", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/08_profit_heatmap.png")
plt.close()
print("✅ Chart 8 saved: Profit Heatmap")

# ============================================================
# STEP 4 — Export Summary to Excel
# ============================================================
with pd.ExcelWriter("Sales_Analysis_Summary.xlsx", engine="openpyxl") as writer:
    kpi.to_excel(writer, sheet_name="KPI Overview", index=False)
    monthly.to_excel(writer, sheet_name="Monthly Trend", index=False)
    region.to_excel(writer, sheet_name="Region Analysis", index=False)
    category.to_excel(writer, sheet_name="Category Sales", index=False)
    subcat.to_excel(writer, sheet_name="SubCategory Top10", index=False)
    segment.to_excel(writer, sheet_name="Customer Segments", index=False)
    yoy.to_excel(writer, sheet_name="YoY Growth", index=False)

print("\n✅ Excel summary exported: Sales_Analysis_Summary.xlsx")
print("\n🎉 All done! Charts saved in /charts folder")
print("   Upload everything to GitHub and you're set!")