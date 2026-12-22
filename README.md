# Zippto Night Owl Analysis

**End-to-end food-delivery business analytics | Python · SQL · Unit Economics · Experiment Analysis · Streamlit**

[![Live Dashboard](https://img.shields.io/badge/Live%20Dashboard-Open%20Streamlit-ff4b4b?logo=streamlit&logoColor=white)](https://zippto-night-owl-analysisgit-pvrsfvnjb4rzv4jtwqs3sk.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Analytics](https://img.shields.io/badge/Focus-Business%20Analytics-6f42c1)]()

## Overview

Zippto Night Owl Analysis is an end-to-end analytics project built from supplied v1.1 source files. It investigates the operational and financial performance of a food-delivery service during late-night hours and compares it with daytime performance.

The work combines data preparation, exploratory and business analysis, unit-economics calculations, experiment evaluation, spreadsheet reporting, SQL analysis guidance, and an interactive Streamlit dashboard. The goal is to turn transactional data into decision-ready insights for business stakeholders.

## Business Questions

- How does night-time performance compare with daytime performance?
- What are the differences in order volume, average order value and contribution per order?
- How do refunds, delivery operations and city-level performance affect the economics?
- Does the free-delivery experiment increase orders, and does that translate into stronger contribution economics?
- What operational changes should be prioritised based on the analysis?

## Results Snapshot

| Metric | Result |
|---|---:|
| Clean delivered, non-test orders | 316,981 |
| Night order share since launch | 16.89% |
| Night contribution per order | -₹25.62 |
| Day contribution per order | ₹94.88 |

**Interpretation:** The reported contribution per order is negative for night operations and positive for day operations. This points to a need for targeted operational and commercial decisions rather than judging performance on order volume alone.

## Analysis Workflow

1. **Data preparation** — work with the supplied source files and generate cleaned outputs.
2. **Business analysis** — examine order performance and business KPIs across time periods and operating dimensions.
3. **Unit economics** — evaluate contribution per order to understand the economics of night versus day operations.
4. **SQL analysis** — provide DuckDB-compatible SQL for answering business questions.
5. **Experiment analysis** — assess the free-delivery experiment and distinguish order lift from contribution impact.
6. **Reporting** — produce Excel workbooks, notebooks and written decision-support reports.
7. **Dashboard** — present key metrics and analysis through a Streamlit and Plotly CFO decision dashboard.

## Technology Stack

| Technology | Use |
|---|---|
| Python | Analysis and project build workflow |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical calculations |
| SciPy | Statistical analysis |
| DuckDB | SQL analytics |
| Streamlit | Interactive dashboard |
| Plotly | Interactive data visualisation |
| Microsoft Excel / OpenPyXL | Spreadsheet reporting and workbooks |
| Jupyter Notebook / nbformat | Analysis notebooks |

## Repository Structure

```text
Zippto-Night-Owl-Analysis/
├── data/                       # Supplied source datasets
├── outputs/                    # Generated cleaned data and analysis tables
├── excel/                      # Audit and analysis workbooks
├── notebooks/                  # Step-by-step analysis notebooks
├── sql/                        # DuckDB-compatible SQL analysis
├── dashboard/                  # Streamlit dashboard application
├── reports/                    # Data-quality report, CFO memo and AI judgment log
├── reference_previous_outputs/ # Reference outputs, where applicable
├── build_project.py            # Project build and processing script
├── requirements.txt            # Python dependencies
└── README.md
```

## Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/snehajalihal/Zippto-Night-Owl-Analysis.git
cd Zippto-Night-Owl-Analysis
```

**2. Create and activate a virtual environment**

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Build project outputs**

```bash
python build_project.py
```

**5. Launch the dashboard**

```bash
streamlit run dashboard/app.py
```

## Dashboard

Explore the deployed interactive dashboard:

**[Launch Zippto Night Owl CFO Decision Dashboard](https://zippto-night-owl-analysisgit-pvrsfvnjb4rzv4jtwqs3sk.streamlit.app/)**

## Business Takeaway

The results snapshot shows a clear difference between night and day contribution per order. The project emphasises evaluating profitability and unit economics alongside volume, and using experiment results to make commercially sound decisions.

## Skills Demonstrated

- Data cleaning and preparation
- Exploratory data analysis
- Python-based business analytics
- SQL and DuckDB
- KPI and unit-economics analysis
- Experiment and statistical analysis
- Excel reporting
- Interactive dashboard development
- Business insight communication

---

**Project:** Zippto Night Owl Analysis  
**Author:** [Sneha Jalihal](https://github.com/snehajalihal)  
**Dashboard:** [Streamlit App](https://zippto-night-owl-analysisgit-pvrsfvnjb4rzv4jtwqs3sk.streamlit.app/)
