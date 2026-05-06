# 🛒 Retail Sales Performance Analysis

**Author:** Vikas Mandal  
**Tools:** Python | SQL | Excel  
**Dataset:** Superstore Sales Dataset (Kaggle)

---

## 📌 Project Overview

This project performs an end-to-end analysis of a retail superstore's sales data to uncover revenue trends, regional performance gaps, and the impact of discounting on profitability. The goal is to turn raw transaction data into actionable business insights.

---

## 🎯 Business Questions Answered

1. What is the overall revenue, profit, and order volume?
2. Which regions and states are most/least profitable?
3. How do sales trend month-over-month and year-over-year?
4. Which product categories and sub-categories drive the most revenue?
5. Do high discounts hurt profitability? By how much?
6. Which customer segments generate the highest order value?

---

## 🔑 Key Findings

- **West region** leads in total sales; **Central region** has the lowest profit margin
- **Technology** category has the highest sales but **Office Supplies** has the best margin
- Orders with **discount > 30%** consistently result in **negative profit** — a critical pricing risk
- **Q4 (Oct–Dec)** shows a seasonal revenue spike of approximately 23% above average
- **Consumer segment** accounts for the largest share of orders but **Corporate** has higher average order value

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python (Pandas) | Data loading, cleaning, transformation |
| SQLite3 | In-memory SQL queries for aggregations |
| Matplotlib / Seaborn | Data visualization (8 charts) |
| Excel (openpyxl) | Summary export for stakeholder reporting |

---

## 📁 Project Structure

```
retail-sales-analysis/
│
├── analysis.py                  # Main Python script (all analysis + charts)
├── analysis_queries.sql         # Standalone SQL queries (SQLite)
├── Sales_Analysis_Summary.xlsx  # Excel summary with all query results
├── superstore.csv               # Source dataset (from Kaggle)
│
└── charts/
    ├── 01_monthly_sales_trend.png
    ├── 02_sales_profit_by_region.png
    ├── 03_sales_by_category_pie.png
    ├── 04_top10_subcategories.png
    ├── 05_discount_vs_profit.png
    ├── 06_customer_segment.png
    ├── 07_yoy_growth.png
    └── 08_profit_heatmap.png
```

---

## ▶️ How to Run

**1. Install dependencies**
```bash
pip install pandas matplotlib seaborn openpyxl
```

**2. Place your dataset**
```
Put superstore.csv in the same folder as analysis.py
```

**3. Run the script**
```bash
python analysis.py
```

Charts will be saved in the `/charts` folder.  
Excel summary will be saved as `Sales_Analysis_Summary.xlsx`.

---

## 📊 Sample Charts

> *(Add screenshots of your charts here after running the script)*

---

## 💡 Insights & Recommendations

| Insight | Recommendation |
|---------|---------------|
| Discounts above 30% result in losses | Cap discounts at 20% for most categories |
| Central region is underperforming | Investigate logistics costs and local competition |
| Q4 spike is consistent every year | Pre-stock inventory by September to meet demand |
| Tables sub-category has the worst profit margin | Review supplier contracts or discontinue low-margin SKUs |

---

## 🔗 Connect

**LinkedIn:** [linkedin.com/in/vikas-mandal-440203267](https://linkedin.com/in/vikas-mandal-440203267)  
**Email:** vikasmandal0712@gmail.com
