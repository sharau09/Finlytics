<div align="center">

# Finlytics

**Personal Finance Intelligence — understand your money through data.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-scikit--learn-F7931E?logo=scikitlearn&logoColor=white)\n![CI](https://github.com/sharau09/Finlytics/actions/workflows/ci.yml/badge.svg)

</div>

---

## Overview

Finlytics is a Streamlit-based personal finance analytics application that brings everyday money management and financial analysis into one workspace. It helps users understand income, expenses, budgets, savings progress and cash flow through interactive dashboards and data-driven insights.

## Features

| Module | Capabilities |
|---|---|
| Transactions | Add, review, edit, delete, search and filter expenses |
| Dashboard | Financial summaries and interactive visualizations |
| Analytics | Daily, monthly and category-level spending analysis |
| Predictions | Monthly expense forecasts and model evaluation |
| Budgets | Category-based monthly budgets and utilization tracking |
| Savings goals | Goal creation, contributions and progress tracking |
| Cash flow | Income-versus-expense trends and net cash flow |
| Financial health | Indicators based on recorded income and spending |
| Income | Income records, sources and reporting |

## Tech stack

- **Application:** Python, Streamlit
- **Database:** PostgreSQL, Psycopg 3
- **Data processing:** Pandas, NumPy
- **Visualization:** Plotly, Matplotlib
- **Machine learning:** Scikit-learn

## Project structure

```text
Finlytics/
├── .streamlit/
│   ├── config.toml
│   └── secrets.toml.example
├── pages/
├── sample_data/
│   └── expenses_sample.csv
├── App.py
├── database.py
├── main.py
├── requirements.txt
├── schema.sql
└── README.md
```

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/sharau09/Finlytics.git
   cd Finlytics
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell: `.venv\Scripts\Activate.ps1`

   macOS / Linux: `source .venv/bin/activate`

3. Install dependencies:

   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Create a PostgreSQL database named `finsight` and apply the schema:

   ```bash
   psql -U postgres -d finsight -f schema.sql
   ```

5. Configure the database using the `DATABASE_URL` environment variable, or copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and update the values. Never commit real credentials.

6. Start the application:

   ```bash
   streamlit run App.py
   ```

## Notes

- Forecasts are estimates and depend on the quality and amount of historical data.
- Financial health indicators reflect only the records entered by the user.
- This is an educational portfolio project, not a regulated financial advisory service.
- A configured PostgreSQL instance is required for data-backed features.

## Maintainer

**Sharau Jagtap** · MCA — Data Science | AI & Machine Learning  
[GitHub](https://github.com/sharau09)

> Attribution: the supplied source project credited Akash Jadhav as its original author. This repository preserves that attribution and identifies Sharau Jagtap as the current maintainer; it does not claim original authorship of the supplied implementation.

---

*Making personal finance easier to understand through data.*
