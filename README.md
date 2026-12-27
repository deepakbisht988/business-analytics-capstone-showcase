# AI-Powered Business Intelligence & Customer Analytics Platform

## Project Overview

An end-to-end Data Analytics capstone project demonstrating the complete business analytics workflow, from data exploration and statistical analysis to business intelligence dashboards and AI-assisted insights.

The project combines Python, SQL, statistical analysis, business intelligence tools, and a Django-based analytics portal.

## Live Project Demo

**Live Django Portal:** https://business-analytics-capstone-showcase.onrender.com/

**CSV Analyzer:** https://business-analytics-capstone-showcase.onrender.com/data-analyzer/

### Public Demo Login

The following shared demo account is available to visitors:

- **Username:** `admec_capstone`
- **Password:** `AdmecDemo-2026!Portal`

This is a standard user account, not a Django administrator or superuser account. Do not use it for private or sensitive information.

> The Django portal and CSV Analyzer are deployed on Render. Login is required to access the protected analytics features.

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

## CSV Analyzer

The CSV Analyzer is a general-purpose data analysis feature designed to work with CSV datasets from different domains, including education, HR, sales, marketing and finance.

### Features

- Login-protected CSV uploads.
- File validation, encoding detection and delimiter detection.
- Maximum upload size of 10 MB.
- Maximum dataset size of 100,000 rows and 200 columns.
- Automatic dataset profiling and column-level statistics.
- Automatic whitespace trimming.
- Automatic removal of exact duplicate rows.
- Missing-value and possible-outlier reporting.
- Numeric descriptive statistics and categorical frequency analysis.
- Pairwise Pearson correlation analysis.
- Interactive charts.
- Downloadable analyzed CSV file named `analyzed_dataset.csv`.
- Downloadable text analysis report.
- Temporary upload storage and expired-file cleanup.
- User-specific upload access protection.

### Automatic cleaning behaviour

Cleaning is performed automatically by the backend. Visitors do not select cleaning options.

- Leading and trailing whitespace is trimmed.
- Exact duplicate rows are removed.
- Missing values are reported, not automatically filled.
- Possible outliers are reported, not automatically removed.
- The original uploaded file is preserved separately from the cleaned output.

### Data handling and limitations

- Uploaded CSV data is not inserted into the existing business database.
- Uploads use temporary server storage.
- Temporary files become eligible for cleanup after two hours; cleanup is triggered by subsequent requests, not a background scheduler.
- Download your results before your login session expires.
- Analysis results are exploratory and do not establish causation.

## Technologies

Python, Django, Pandas, NumPy (via Pandas), Jupyter Notebook, MySQL, PostgreSQL, Microsoft Excel, Power BI, Tableau, Chart.js, Matplotlib and Ollama.

## Dataset

The business analytics capstone uses synthetic sample business data covering seven related tables:

| Table | Records |
|---|---:|
| Customers | 5,000 |
| Products | 500 |
| Employees | 100 |
| Regions | 10 |
| Orders | 20,000 |
| Order Items | 49,963 |
| Payments | 20,000 |
| **Total** | **95,573** |

### Download the capstone dataset

The complete dataset is available as a ZIP archive:

`django_portal_deployment/static/datasets/business_analytics_dataset.zip`

The archive contains seven CSV files and a README. All original table columns have been preserved.

The dataset can be used with Excel, Python, MySQL, Power BI, Tableau and other analytics tools.

The downloadable dataset is a separate sample-data asset. It does not modify or replace the original MySQL database or the production Django database.

The CSV Analyzer is a separate general-purpose module and can analyze other compatible CSV files.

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
$env:DJANGO_SECRET_KEY = (python -c "import secrets; print(secrets.token_urlsafe(50))")
$env:DJANGO_DEBUG = "True"
$env:DJANGO_DB_ENGINE = "sqlite"
$env:NEON_DATABASE_URL = ""
$env:DATABASE_URL = ""
$env:DEMO_ACCOUNT_PASSWORD = "AdmecDemo-2026!Portal"
```

The demo-account password variable is required when applying the demo-account migration. The public demo credentials are intentionally shared for showcase access. Never commit private production secrets or database credentials.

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

The Data Analytics capstone includes business analytics modules and a Django-based analytics portal.

The CSV Analyzer includes:

- Login-protected CSV uploads.
- File validation and automatic data profiling.
- Automatic whitespace trimming and duplicate-row removal.
- Missing-value and possible-outlier reporting.
- Exploratory analysis, statistics and interactive charts.
- Analyzed CSV and analysis report downloads.
- Temporary file cleanup and user-specific upload access protection.

The dashboard includes a downloadable archive of the seven-table capstone sample dataset.

The production Django portal uses Neon PostgreSQL. CSV uploads are processed separately in temporary storage and are not inserted into the existing business database.

Power BI, Python and Ollama integration remains a separate project component and is not embedded into Django.