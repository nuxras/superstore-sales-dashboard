# Superstore Sales & Revenue Dashboard

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2C2D72?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-239120?style=for-the-badge&logo=plotly&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Statsmodels](https://img.shields.io/badge/Statsmodels-1F77B4?style=for-the-badge&logo=python&logoColor=white)

## Project Overview
This project presents an end-to-end data analysis workflow for an American retail superstore. The objective is to understand revenue and profit trends, identify peak and low performance periods, and provide actionable, data-driven strategic recommendations. It includes comprehensive exploratory data analysis, time series decomposition, and an interactive dashboard for intuitive data exploration.

## Project Structure
```text
superstore-sales-dashboard/
├── app/
│   ├── dashboard.py         # Streamlit interactive dashboard application
│   └── requirements.txt     # Python dependencies
├── dashboard/               # Exported visualization PNGs
│   ├── 01_Revenue_Trend.png
│   ├── 02_Profit_Trend.png
│   ├── 03_Quarterly_Performance.png
│   ├── 04_Category_Breakdown.png
│   └── 05_Top_Products.png
├── data/
│   └── Sample - Superstore.csv # Raw dataset
├── notebook/
│   └── sales_analysis.ipynb # End-to-End Jupyter Notebook analysis
├── presentation_summary.md  # Executive summary slide deck content
└── README.md                # Project documentation
```

## How to Install and Run

1. **Clone the repository** (if applicable) or navigate to the project directory:
   ```bash
   cd superstore-sales-dashboard
   ```

2. **Install the required dependencies**:
   ```bash
   pip install -r app/requirements.txt
   ```

3. **Run the Streamlit Dashboard**:
   ```bash
   streamlit run app/dashboard.py
   ```
   The dashboard will automatically open in your default web browser.

## Key Findings & Recommendations

- **Fact**: Q4 (November & December) generates disproportionately high revenue but often experiences dips in overall profit margins due to aggressive holiday discounting.
  - **Recommendation**: Optimize Q4 discounting strategies by offering tiered promotions (e.g., spend $X to save $Y) to protect profit margins while maintaining high sales volume.
- **Fact**: Specific furniture sub-categories, such as Tables and Bookcases, operate at negative profit margins, effectively acting as loss leaders.
  - **Recommendation**: Review the pricing and supplier costs for these items. Consider bundling these low-margin items with high-margin items (like office supplies) to offset absolute losses.
- **Fact**: Office supplies like Labels, Paper, and Envelopes yield the highest profit margins (>40%) despite contributing less to overall top-line revenue.
  - **Recommendation**: Increase marketing and cross-selling efforts for these high-margin items during the checkout process to significantly boost overall profitability.

## Model/Analysis Highlights
- **Time Series Decomposition**: Utilized `statsmodels` to decompose monthly revenue into trend, seasonality, and residual components, proving a steady multi-year upward trajectory beneath volatile seasonal spikes.
- **Loss Leader Identification**: Segmented top-selling products versus most unprofitable products to identify critical leaks in revenue efficiency.
- **Profit Margin Heatmaps**: Visualized profitability across categories and sub-categories to quickly identify the most and least lucrative business areas.

## Dashboard Preview

![Superstore Dashboard](dashboard/streamlit_app.png)
*(Interactive Streamlit Dashboard showcasing filters, KPI metrics, and Plotly visualizations)*
