# Nassau Candy Distributor — Product Profitability Analytics

## Project structure

- `data/raw/`: original source CSV (do not edit).
- `data/processed/`: canonical cleaned dataset created by notebook 02.
- `notebooks/`: six ordered Jupyter analysis notebooks.
- `dashboard/analytics.py`: shared cleaning and KPI logic.
- `dashboard/app.py`: Streamlit interactive dashboard.
- `dashboard/components.py`: reusable dashboard UI components.
- `dashboard/build_deliverables.py`: exports CSVs, Excel and written summaries.
- `reports/generated/`: generated quality report, workbook and written reports.

## Setup (Windows PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run notebooks in order

Open the project root in VS Code. Select the `venv` Jupyter kernel and run:

1. `notebooks/01_data_understanding.ipynb`
2. `notebooks/02_data_cleaning.ipynb` — creates `data/processed/cleaned_nassau.csv` and the quality report.
3. `notebooks/03_exploratory_analysis.ipynb`
4. `notebooks/04_product_profitability.ipynb`
5. `notebooks/05_division_analysis.ipynb`
6. `notebooks/06_pareto_cost_analysis.ipynb`

**Important:** run notebook 02 before opening the dashboard. The dashboard reads the cleaned dataset created by this notebook.

## Run dashboard

From the project root:

```powershell
streamlit run dashboard/app.py
```

## Build deliverables

From the project root:

```powershell
python dashboard/build_deliverables.py
```

## Analytical definitions and caveats

- Weighted gross margin = sum(Gross Profit) / sum(Sales) × 100.
- Gross profit is reconciled to Sales − Cost; it is not net profit.
- The 60% margin benchmark is an illustrative, configurable assumption, not a confirmed company target.
- Product-to-factory links and coordinates are provided reference data. They are not actual shipment routes.
- The source contains implausible multi-year order-to-ship date lags and Order ID year mismatches; no route-efficiency or delivery-performance claims should be made until corrected.


# 🍫 Nassau Candy Distributor – Sales & Profitability Analytics

## Project Overview

Nassau Candy Distributor Analytics is an end-to-end data analytics project designed to transform raw sales data into meaningful business insights. The project focuses on evaluating product-level profitability, revenue performance, gross margins, cost structures, division-wise contributions, and factory-level performance.

Using Python-based data analysis and an interactive Streamlit dashboard, the system helps identify high-performing products, low-margin products, revenue concentration, and potential areas for financial improvement.

The project follows a structured data analytics workflow, starting with data understanding and cleaning, followed by exploratory data analysis, profitability analysis, division analysis, Pareto analysis, cost diagnostics, and interactive business intelligence visualization.

## Key Features

- **Data Understanding & Cleaning:** Data validation, missing-value handling, duplicate checks, data type conversion, and data quality reporting.
- **Exploratory Data Analysis:** Analyze sales trends, distributions, product performance, and business patterns.
- **Product Profitability Analysis:** Evaluate revenue, total cost, gross profit, gross margin, and profit contribution at product level.
- **Division-Wise Analysis:** Compare Chocolate, Sugar, and Other divisions based on revenue, profitability, and margin performance.
- **Pareto Analysis:** Identify products contributing the largest share of total revenue and gross profit.
- **Cost & Margin Diagnostics:** Analyze cost-to-sales ratios, margin risks, and products requiring financial attention.
- **Factory-Level Analysis:** Evaluate product-to-factory mappings and factory-wise financial performance.
- **Interactive Dashboard:** Explore business performance through interactive filters, KPI cards, charts, and analytical sections.

## Technology Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Jupyter Notebook
- VS Code

## Project Workflow

1. Data Understanding
2. Data Cleaning and Validation
3. Exploratory Data Analysis
4. Product Profitability Analysis
5. Division-Wise Analysis
6. Pareto and Cost Analysis
7. Interactive Dashboard Development

## Business Objectives

- Identify the most profitable products.
- Understand revenue and profit contribution across divisions.
- Evaluate gross margin and cost efficiency.
- Identify products with potential margin risks.
- Understand revenue and profit concentration using Pareto analysis.
- Evaluate factory-level financial performance.
- Support data-driven business decisions through interactive visualizations.

## Dashboard

The Streamlit dashboard provides an interactive interface for exploring product profitability, division performance, cost and margin risks, revenue concentration, and factory-level analytics.

## Project Outcome

The project demonstrates how raw business transaction data can be transformed into structured analytical datasets, financial performance metrics, and interactive visualizations to support business intelligence and strategic decision-making.

**Developed as a practical data analytics project using Python and modern data visualization technologies.**