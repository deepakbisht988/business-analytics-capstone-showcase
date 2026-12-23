# AI-Powered Business Intelligence & Customer Analytics Platform

## Project Overview

An end-to-end Data Analytics capstone project demonstrating the complete business analytics workflow, from data exploration and statistical analysis to business intelligence dashboards and AI-assisted insights.

The project combines Python, SQL, statistical analysis, business intelligence tools, and a Django-based analytics portal.

## Live Project Demo

**Live Django Portal:** https://business-analytics-capstone-showcase.onrender.com/

**Django Admin:** https://business-analytics-capstone-showcase.onrender.com/admin/

*Login credentials are private and are not shared publicly.*

> The Django portal and Universal CSV Data Analyzer are deployed and live. The CSV Analyzer is available to authenticated users.

## Project Modules

| Module | Description |
|---|---|
| Django Analytics Portal | Login-protected business analytics portal and dashboard |
| Universal CSV Data Analyzer | Upload, validate, profile, clean, analyze, visualize and download results from CSV datasets |
| Exploratory Data Analysis | Jupyter notebooks, data exploration, visualizations and findings |
| Statistical Analysis | Statistical analysis notebooks, results and interpretations |
| Excel Analytics | Excel workbook and business dashboard |
| Power BI | Interactive business intelligence dashboard |
| Tableau | Interactive data visualization and dashboard |
| MySQL | Relational database schema and analytical SQL queries |
| Power BI AI Integration | Separate Python, Power BI and Ollama integration |

## Universal CSV Data Analyzer

The CSV Analyzer is a general-purpose data analysis feature designed to work with datasets from different domains, including education, HR, sales, marketing and finance.

### Features

- Login-protected CSV uploads.
- File validation, encoding detection and delimiter detection.
- Upload limits and malformed-file handling.
- Automatic dataset profiling and column-level statistics.
- Missing-value and duplicate-row analysis.
- User-controlled whitespace trimming and duplicate removal.
- Original data preserved separately from cleaned output.
- Numeric descriptive statistics and categorical frequency analysis.
- Pairwise Pearson correlation analysis.
- Automatic interactive charts.
- Downloadable cleaned CSV files.
- Downloadable text analysis reports.
- Temporary upload storage and expired-file cleanup.
- User-specific upload access protection.

### Data handling and limitations

- Uploaded CSV data is not inserted into the existing business database.
- Cleaning operations do not silently fill missing values or remove detected outliers.
- The original uploaded data is preserved during analysis.
- Maximum upload size: 10 MB.
- Maximum dataset size: 100,000 rows and 200 columns.
- Uploads use temporary server storage and expired files are cleaned up.
- Analysis results are exploratory and do not establish causation.

## Technologies

Python, Django, Pandas, NumPy (via Pandas), Jupyter Notebook, MySQL, PostgreSQL, Microsoft Excel, Power BI, Tableau, Chart.js, Matplotlib and Ollama.

## Dataset

The business analytics project uses synthetic business data covering:

- 5,000 customers
- 500 products
- 100 employees
- 10 regions
- 20,000 orders
- 49,963 order items
- 20,000 payments

The Universal CSV Data Analyzer is separate from this business dataset and can analyze other compatible CSV files.

## Repository Structure

- `django_portal_deployment/` — Django analytics portal and CSV Analyzer
- `exploratory_data_analysis/` — EDA notebooks
- `statistics/` — Statistical analysis notebooks
- `excel/` — Excel workbook
- `powerbi/` — Main Power BI dashboard
- `tableau/` — Tableau workbook
- `mysql/` — SQL schema and queries
- `powerbi_ai_integration/` — Separate Python, Power BI and Ollama integration
- `documentation/` — Project documentation
- `screenshots/` — Project screenshots

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/deepakbisht988/business-analytics-capstone-showcase.git
cd business-analytics-capstone-showcase/django_portal_deployment
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure local environment variables

For local SQLite development, set these variables in PowerShell:

```powershell
$env:DJANGO_SECRET_KEY = python -c "import secrets; print(secrets.token_urlsafe(50))"
$env:DJANGO_DEBUG = "True"
$env:DJANGO_DB_ENGINE = "sqlite"
$env:NEON_DATABASE_URL = ""
$env:DATABASE_URL = ""
```

These variables apply to the current PowerShell session. Use a persistent, private environment configuration for longer development sessions. Never commit real secrets or database credentials.

### 5. Apply migrations

```powershell
python manage.py migrate
```

### 6. Create an administrator account (optional)

```powershell
python manage.py createsuperuser
```

### 7. Start the development server

```powershell
python manage.py runserver
```

Open:

http://127.0.0.1:8000/

## Running Tests

From the `django_portal_deployment` directory, configure the local test environment and run:

```powershell
$env:DJANGO_SECRET_KEY = python -c "import secrets; print(secrets.token_urlsafe(50))"
$env:NEON_DATABASE_URL = ""
$env:DATABASE_URL = ""
$env:DJANGO_DB_ENGINE = "sqlite"

python manage.py check
python manage.py test --verbosity 2
```

## Deployment

The Django analytics portal and Universal CSV Data Analyzer are deployed on Render:

**Production Portal:** https://business-analytics-capstone-showcase.onrender.com/

**Universal CSV Data Analyzer:** https://business-analytics-capstone-showcase.onrender.com/data-analyzer/

The CSV Analyzer requires users to log in before uploading and analyzing datasets.

The production database uses Neon PostgreSQL through the `NEON_DATABASE_URL` environment variable.

The Django application uses Gunicorn and WhiteNoise for production serving and static files.

Production environment configuration is maintained in Render and is not committed to the repository. The local SQLite option is intended for development and testing only.

The production deployment is connected to the GitHub `main` branch.

## Database and Integration Separation

- The original MySQL business database is kept separate from CSV uploads.
- The production Django portal uses Neon PostgreSQL.
- CSV uploads are processed in temporary storage and are not inserted into the business database.
- Power BI, Python and Ollama integration remains a separate project component and is not embedded into Django.

## Project Status

The Data Analytics capstone includes completed business analytics modules and a live Django analytics portal.

The Universal CSV Data Analyzer has been implemented, tested and successfully deployed to Render.

Its production functionality has been verified, including:

- Login-protected CSV uploads and session handling.
- File validation and automatic data profiling.
- User-controlled data cleaning.
- Exploratory analysis, statistics and interactive charts.
- Cleaned CSV and analysis report downloads.
- Temporary file cleanup and user-specific upload access protection.

The project uses Neon PostgreSQL for the production Django portal. Uploaded CSV datasets are processed separately in temporary storage and are not inserted into the existing business database.

The Power BI, Python and Ollama integration remains a separate project component.