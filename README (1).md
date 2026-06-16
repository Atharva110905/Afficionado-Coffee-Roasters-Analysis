# ☕ Afficionado Coffee Roasters — Sales Trend & Time-Based Performance Analysis

![Python](https://img.shields.io/badge/Python-3.12-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=flat-square&logo=streamlit)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=flat-square&logo=pandas)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75?style=flat-square&logo=plotly)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=flat-square)

> A comprehensive Exploratory Data Analysis (EDA) project on 149,116 sales transactions from Afficionado Coffee Roasters' three New York City locations across 2025 — uncovering temporal demand patterns to support data-driven operational decisions.

---

## 📌 Table of Contents
- [Background](#-background)
- [Problem Statement](#-problem-statement)
- [Objectives](#-objectives)
- [Dataset](#-dataset)
- [Project Structure](#-project-structure)
- [Methodology](#-methodology)
- [Key Findings](#-key-findings)
- [Deliverables](#-deliverables)
- [How to Run](#-how-to-run)
- [Tech Stack](#-tech-stack)

---

## 🏪 Background

In specialty coffee retail, **when** sales occur is just as important as **what** is sold. Poor understanding of temporal demand patterns results in:

- 🔴 Overstaffing during slow hours → wasted labor costs
- 🔴 Understaffing during rush periods → poor customer experience
- 🔴 Inconsistent service quality across locations
- 🔴 Reactive, intuition-driven operational decisions

This project replaces guesswork with **quantitative, evidence-based insights**.

---

## ❓ Problem Statement

Despite having transaction-level data, Afficionado Coffee Roasters currently lacks:
- A consolidated view of sales trends over time
- Clear identification of peak and off-peak days
- Hourly demand insights across different store locations

---

## 🎯 Objectives

**Primary:**
- Identify overall sales trends across 2025
- Determine busiest and slowest days of the week
- Identify peak transaction hours

**Secondary:**
- Compare temporal demand patterns across store locations
- Support staff scheduling and operational planning
- Provide evidence-based explanations for observed patterns

---

## 📊 Dataset

| Column | Description |
|---|---|
| `transaction_id` | Unique identifier per transaction |
| `year` | Transaction year (2025) |
| `transaction_time` | Time of transaction (HH:MM:SS) |
| `transaction_qty` | Quantity purchased |
| `unit_price` | Price per unit (USD) |
| `store_id` | Store identifier |
| `store_location` | Physical store location |
| `product_id` | Unique product identifier |
| `product_category` | Broad product group |
| `product_type` | Product variant within category |
| `product_detail` | Detailed attributes (flavor/blend) |

**Dataset Stats:**
- 📦 149,116 total transactions
- 🏪 3 store locations (Lower Manhattan, Hell's Kitchen, Astoria)
- 💰 $698,812 total revenue
- 📅 Full year 2025

---

## 📁 Project Structure

```
Afficionado-Coffee-Roasters-Analysis/
│
├── 📄 streamlit_app.py              # Interactive Streamlit dashboard
├── 🐍 eda_analysis.py               # EDA & analysis script (run first)
│
├── 📝 Afficionado_Research_Paper.pdf    # Full 12-section research paper
├── 📝 Afficionado_Executive_Summary.pdf # 2-page management summary
│
└── 📖 README.md                     # Project documentation
```

---

## 🔬 Methodology

### Step 1 — Data Ingestion & Validation
- Load dataset, validate timestamps
- Check for missing values, duplicates
- Verify logical consistency (positive qty & price)

### Step 2 — Feature Engineering
- Revenue = `transaction_qty × unit_price`
- Extract hour of day, day of week
- Assign time buckets:
  - 🌅 Morning (6–11 AM)
  - ☀️ Afternoon (12–16 PM)
  - 🌆 Evening (17–21 PM)
  - 🌙 Late Hours (22–5 AM)

### Step 3 — Four Core Analyses
1. **Sales Trend Analysis** — Daily & weekly revenue patterns
2. **Day-of-Week Analysis** — Busiest vs slowest days
3. **Time-of-Day Analysis** — Hourly demand curves & peak identification
4. **Cross-Location Comparison** — Store vs store heatmap analysis

---

## 🔑 Key Findings

| Finding | Evidence |
|---|---|
| ⏰ **10:00 AM is the universal peak hour** | 18,545 transactions — highest of any hour |
| 🌅 **Morning drives 55.6% of revenue** | $388,289 earned before noon |
| 📅 **Revenue is flat across all 7 days** | Only $1,870 difference between best & worst day |
| 🗓️ **Thursday is the busiest day** | $101,045 vs $99,175 on slowest (Tuesday) |
| 🏪 **All 3 stores peak simultaneously** | 10 AM peak confirmed at every location |
| ☕ **Coffee = 38.6% of revenue** | $269,952 out of $698,812 total |
| 🍵 **Tea is a major hidden driver** | 28.1% revenue share ($196,406) |

---

## 📦 Deliverables

| # | Deliverable | Description |
|---|---|---|
| 1 | `Afficionado_Research_Paper.pdf` | 12-section EDA report with methodology, analyses, findings & recommendations |
| 2 | `Afficionado_Executive_Summary.pdf` | 2-page non-technical summary for management/stakeholders |
| 3 | `streamlit_app.py` | Interactive live analytics dashboard |
| 4 | `eda_analysis.py` | Commented Python EDA script with 4 static chart outputs |

---

## 🚀 How to Run

### Prerequisites
```bash
pip install streamlit pandas plotly matplotlib seaborn
```

### Step 1 — Run EDA Script (generates charts & cleaned data)
```bash
python eda_analysis.py
```

### Step 2 — Launch Streamlit Dashboard
```bash
streamlit run streamlit_app.py
```

> ⚠️ Update the CSV file path in both scripts to match your local file location.

### Dashboard Features
- 🏪 Store location filter
- 📅 Day-of-week multi-selector
- ⏰ Hour range slider
- 📊 Revenue vs Transaction Count toggle
- 📈 Daily trend, hourly curve, heatmap, donut chart, category bars, store comparison

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| Pandas | Data manipulation & analysis |
| Streamlit | Interactive web dashboard |
| Plotly | Interactive charts & visualizations |
| Matplotlib / Seaborn | Static chart generation |
| Git & GitHub | Version control & hosting |

---

## 👨‍💻 Author

**Atharva More**
- GitHub: [@Atharva110905](https://github.com/Atharva110905)
- Project: Unified Mentor — Data Analytics Internship Project 2

---

## 📃 License

This project is for educational purposes as part of the Unified Mentor Data Analytics program.

---

<div align="center">
  <strong>☕ Built with data, brewed with insights.</strong>
</div>
