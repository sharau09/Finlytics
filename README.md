# Finlytics

<p align="center">
  <strong>Personal Finance Analytics & Intelligence</strong><br/>
  A data-driven workspace for tracking income, expenses, budgets, savings goals and cash flow.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql&logoColor=white" alt="PostgreSQL"/>
  <img src="https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white" alt="scikit-learn"/>
  <a href="https://github.com/sharau09/Finlytics/actions/workflows/ci.yml"><img src="https://github.com/sharau09/Finlytics/actions/workflows/ci.yml/badge.svg" alt="CI status"/></a>
</p>

---

## Overview

Finlytics is a Python and Streamlit application backed by PostgreSQL. It brings everyday financial records into one place and turns them into clear summaries, interactive visualizations and basic forecasting insights.

The project is designed as a practical demonstration of application development, relational database integration, data analysis and machine-learning workflows.

## Features

| Area | What it provides |
|---|---|
| Dashboard | Key financial summaries and visual overviews |
| Transactions | Record, review, edit and remove expenses |
| Income | Track income amounts, sources and dates |
| Analytics | Explore spending patterns across dates and categories |
| Predictions | Estimate future expenses from historical records |
| Budgets | Set monthly category budgets and monitor usage |
| Savings goals | Create goals, record contributions and track progress |
| Cash flow | Compare recorded income and expenses over time |
| Financial health | Review simple indicators derived from recorded activity |

## Technology

- **Language:** Python
- **Application:** Streamlit
- **Database:** PostgreSQL, Psycopg 3
- **Data analysis:** Pandas, NumPy
- **Visualization:** Plotly, Matplotlib
- **Machine learning:** Scikit-learn
- **Automation and testing:** GitHub Actions, Python unittest, Streamlit AppTest

## Application structure

```text
Finlytics/
├── .github/
│   └── workflows/
│       └── ci.yml
├── .streamlit/
│   ├── config.toml
│   └── secrets.toml.example
├── pages/
│   ├── 1_Transactions.py
│   ├── ...
│   └── 9_Income.py
├── tests/
│   ├── test_integration.py
│   └── test_database_crud.py
├── App.py
├── database.py
├── main.py
├── requirements.txt
├── schema.sql
└── README.md
```

## Run locally

### 1. Get the project

```bash
git clone https://github.com/sharau09/Finlytics.git
cd Finlytics
```

### 2. Create a virtual environment

**Windows PowerShell**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database (for example, `finsight`) and apply the project schema:

```bash
createdb -U postgres finsight
psql -U postgres -d finsight -f schema.sql
```

Configure the connection using either a `DATABASE_URL` environment variable or Streamlit secrets.

**Option A — environment variable**

PowerShell:
```powershell
$env:DATABASE_URL = "postgresql://USER:PASSWORD@HOST:5432/DATABASE"
```

macOS / Linux:
```bash
export DATABASE_URL="postgresql://USER:PASSWORD@HOST:5432/DATABASE"
```

**Option B — Streamlit secrets**

Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and replace the sample values:

```toml
[database]
dbname = "finsight"
user = "postgres"
password = "your-password"
host = "localhost"
port = "5432"
# Add sslmode = "require" when your database provider requires SSL.
```

Keep real credentials private. The local secrets file is excluded from Git.

### 5. Launch

```bash
streamlit run App.py
```

Streamlit will print the local address for the application in your terminal.

## Run the tests

The automated workflow provisions a temporary PostgreSQL service, initializes `schema.sql`, runs database integration/CRUD tests, checks the numbered Streamlit pages, and smoke-tests the Streamlit server.

To run the test suite locally, first configure `DATABASE_URL` and initialize the schema, then run:

```bash
python -m compileall -q App.py main.py database.py pages tests
python -m unittest discover -s tests -v
```

## Deployment

Finlytics can be deployed to a Streamlit-compatible hosting service.

1. Push the repository to GitHub.
2. Create an app on [Streamlit Community Cloud](https://share.streamlit.io/) and select this repository, branch and `App.py` entry point.
3. Provision a PostgreSQL database that is reachable from the hosting environment.
4. Apply `schema.sql` to that database.
5. Add the database connection values in the hosting platform's app secrets using the TOML structure shown above.
6. Deploy and verify that the app can read and write records.

The PostgreSQL database used by GitHub Actions is temporary CI infrastructure. It is not a persistent database for a deployed application. A live deployment requires your own database and hosting configuration.

## Important notes

- Forecasts are estimates based on available historical records; they are not guaranteed outcomes.
- Financial summaries reflect only the information entered into the application.
- This is an educational portfolio project, not a regulated financial, investment or tax advisory service.
- Do not upload real financial records to a public repository. Use synthetic/sample data when sharing the project.

## Maintainer

**Sharau Jagtap**  
MCA — Data Science | AI & Machine Learning

[GitHub Profile](https://github.com/sharau09) · [Repository](https://github.com/sharau09/Finlytics)

> **Attribution:** The supplied source project credited Akash Jadhav as its original author. This repository retains that attribution and identifies Sharau Jagtap as its current maintainer; it does not claim original authorship of the supplied implementation.

---

<p align="center"><sub>Turning financial records into clearer, data-driven insights.</sub></p>
