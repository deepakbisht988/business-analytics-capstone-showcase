# Phase 11 — Django Business Intelligence Portal

**Project:** AI-Powered Business Intelligence and Customer Analytics Platform  
**Phase:** 11 — Django BI Portal  
**Status:** Implementation and authentication completed; documentation and handover  
**Technology:** Python, Django, MySQL, HTML, CSS, JavaScript, Chart.js

---

# 1. Project Overview

## 1.1 Introduction

Phase 11 involved developing a Django-based Business Intelligence (BI) Portal that integrates with the existing MySQL business database.

The portal provides a centralized interface for monitoring business performance, exploring detailed analytics, and accessing interactive visualizations.

It brings together the business metrics and analytical work completed in the earlier project phases into a web-based application.

## 1.2 Business Objectives

The main objectives were:

- Provide centralized access to business intelligence reports.
- Monitor sales, revenue, costs, and profitability.
- Analyze customer purchasing behavior.
- Evaluate product and category performance.
- Compare regional and employee performance.
- Monitor order and payment operations.
- Provide secure authentication and access management.
- Present business insights through interactive dashboards.

## 1.3 Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Web framework | Django |
| Database | MySQL |
| Frontend | HTML |
| Styling | CSS |
| Client-side programming | JavaScript |
| Data visualization | Chart.js |
| Data analysis | Pandas, NumPy |
| Development environment | Visual Studio Code |
| Environment configuration | python-dotenv |
| Database connector | mysqlclient |

## 1.4 Project Architecture

The Django portal contains three main applications:

**Dashboard**
- Displays business KPIs.
- Provides an overview of business performance.
- Presents monthly sales and profit trends.
- Displays category, order-status, and payment-status charts.

**Analytics**
- Contains analytical query services.
- Calculates detailed business metrics.
- Provides six analytical modules.
- Supplies chart and table data to the frontend.

**Accounts**
- Provides user authentication.
- Supports login and logout.
- Uses Django's built-in authentication system.
- Supports administrator and normal-user access.

---

# 2. Technical Documentation

## 2.1 Django Project Structure

The Django application is located inside `django_portal/`.

The main structure is:

```text
django_portal/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── dashboard/
│   ├── views.py
│   └── urls.py
│
├── analytics/
│   ├── services/
│   │   ├── data_access.py
│   │   ├── metrics.py
│   │   ├── validation.py
│   │   └── analytics_queries.py
│   ├── views.py
│   └── urls.py
│
├── accounts/
│   ├── urls.py
│   └── tests.py
│
├── templates/
│   ├── dashboard/
│   ├── analytics/
│   ├── registration/
│   └── base.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── analytics.js
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── manage.py
```

This is the logical project structure. Individual supporting files may differ according to the final implementation.

## 2.2 Application Responsibilities

### Dashboard Application

The dashboard application provides the main BI interface.

Responsibilities:

- Retrieve business KPI values.
- Display financial and operational metrics.
- Present monthly sales and profit trends.
- Display category performance.
- Visualize order and payment status.

### Analytics Application

The analytics application contains the analytical services and detailed report pages.

Important service files:

**data_access.py**
- Provides database access utilities.
- Retrieves business-table counts.
- Checks database connectivity.

**metrics.py**
- Calculates business KPIs.
- Provides the main dashboard metrics.
- Supplies dashboard chart data.

**validation.py**
- Validates calculated business metrics.
- Checks important financial and operational totals.

**analytics_queries.py**
- Contains the six detailed analytical query services.
- Retrieves data for charts and analytical tables.

### Accounts Application

The accounts application uses Django authentication.

Responsibilities:

- Login and logout.
- User authentication.
- Protected portal access.
- Integration with Django administration.

## 2.3 Analytical Modules

The portal contains six detailed analytics modules.

### 1. Sales Analysis

Provides:
- Monthly sales trends.
- Monthly profit trends.
- Regional sales comparisons.
- Regional order counts.

### 2. Customer Analytics

Provides:
- Customer segment analysis.
- Purchasing customer counts.
- Customer sales contribution.
- Top customer analysis.

### 3. Product Analysis

Provides:
- Category-level sales.
- Category-level profit.
- Units sold.
- Top-performing products.

### 4. Regional and Employee Performance

Provides:
- Regional sales performance.
- Regional profitability.
- Employee sales performance.
- Employee profit comparisons.

### 5. Profitability Analysis

Provides:
- Discount-level profitability.
- Category-level profit margins.
- Sales and profit comparisons.
- Profitability analysis across discount bands.

The observed relationship between discount levels and margins is descriptive and should not be interpreted as proof of causation.

### 6. Order and Payment Analysis

Provides:
- Order-status distribution.
- Payment-status distribution.
- Payment-method analysis.
- Payment counts and amounts.

## 2.4 Visualization Architecture

Chart.js is used to render interactive visualizations.

The analytics detail template provides chart data through Django's JSON serialization.

The reusable JavaScript file reads the chart data and renders the appropriate visualizations.

The architecture separates:

- Database queries.
- Business calculations.
- Django views.
- HTML presentation.
- Chart rendering.

This makes the application easier to maintain and extend.

## 2.5 URL Structure

| URL | Purpose |
|---|---|
| `/` | Main BI dashboard |
| `/analytics/` | Analytics overview |
| `/analytics/sales/` | Sales analysis |
| `/analytics/customers/` | Customer analytics |
| `/analytics/products/` | Product analysis |
| `/analytics/regional-employee/` | Regional and employee analysis |
| `/analytics/profitability/` | Profitability analysis |
| `/analytics/operations/` | Order and payment analysis |
| `/accounts/login/` | User login |
| `/accounts/logout/` | Logout endpoint |
| `/admin/` | Django administration |

The logout endpoint should be accessed through the application's POST-based logout form.

---

# 3. Database Documentation

## 3.1 Database Overview

**Database name:** `business_analytics`  
**Database engine:** MySQL

The portal connects to the existing MySQL database created and used in the earlier project phases.

The Django application reads business data through the configured database connection.

## 3.2 Database Tables

| Table | Description | Record Count |
|---|---|---:|
| regions | Region reference data | 10 |
| customers | Customer master data | 5,000 |
| products | Product master data | 500 |
| employees | Employee master data | 100 |
| orders | Order transactions | 20,000 |
| order_items | Order line-item transactions | 49,963 |
| payments | Payment transactions | 20,000 |
| **Total** | **Seven business tables** | **95,573** |

## 3.3 Main Relationships

The business database contains the following logical relationships:

- Regions are associated with customers and employees.
- Customers are associated with orders.
- Employees are associated with orders.
- Regions are associated with orders.
- Orders are associated with order items.
- Products are associated with order items.
- Orders are associated with payment records.

## 3.4 Django Database Integration

The portal uses Django's MySQL database configuration.

The business models were generated and reviewed against the existing database schema.

The business models use:

```python
managed = False
```

This means Django does not manage the creation or deletion of the existing business tables through its normal model migrations.

The portal uses the existing database rather than creating a duplicate business database.

## 3.5 Financial Reconciliation

The following financial values were verified during the project:

| Metric | Verified Value |
|---|---:|
| Gross sales | ₹103,762,798.70 |
| Discounts | ₹5,977,453.49 |
| Net sales | ₹97,785,345.21 |
| Total cost | ₹75,605,175.12 |
| Profit | ₹22,180,170.09 |
| Profit margin | 22.68% |
| Total orders | 20,000 |
| Average order value | Approximately ₹4,889.27 |
| Line items | 49,963 |
| Units sold | 150,148 |
| Purchasing customers | 4,919 |

### Payment Reconciliation

Total payment amount:

₹97,785,344.75

Net sales:

₹97,785,345.21

Difference:

-₹0.46

The difference has been documented and preserved rather than artificially adjusted.

## 3.6 Database Integrity

The business-table record counts were checked after portal implementation and authentication testing.

The original seven business tables remained unchanged.

Database schema changes should be performed only after reviewing the existing database structure and taking an appropriate backup.

---

# 4. Installation and Setup Guide

## 4.1 Prerequisites

Required software:

- Python.
- MySQL Server.
- MySQL client libraries required by mysqlclient.
- Visual Studio Code or another Python IDE.
- Project source files.

## 4.2 Open the Project

Open the project folder:

```text
business-analytics-project/
```

Navigate to:

```text
django_portal/
```

## 4.3 Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If the virtual environment does not exist, create it:

```powershell
python -m venv .venv
```

Then activate it.

## 4.4 Install Dependencies

```powershell
pip install -r requirements.txt
```

The requirements file should reflect the actual project dependencies.

## 4.5 Configure Environment Variables

Use `.env.example` as a reference for creating the local `.env` file.

Configure the following values:

- Django secret key.
- Debug mode.
- Allowed hosts.
- MySQL database name.
- MySQL username.
- MySQL password.
- MySQL host.
- MySQL port.

Never commit the actual `.env` file to a public repository.

## 4.6 Configure MySQL

Ensure that:

1. MySQL Server is running.
2. The `business_analytics` database exists.
3. The seven business tables are present.
4. Database credentials are correct.
5. The configured database user has the required permissions.

## 4.7 Run Django Checks

```powershell
python manage.py check
```

Expected result:

```text
System check identified no issues.
```

## 4.8 Apply Django Migrations

```powershell
python manage.py migrate
```

The existing unmanaged business tables should not be recreated by Django migrations.

## 4.9 Create an Administrator

```powershell
python manage.py createsuperuser
```

Follow the prompts to create administrator credentials.

## 4.10 Start the Portal

```powershell
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

## 4.11 Administration

Open:

```text
http://127.0.0.1:8000/admin/
```

Log in using authorized superuser credentials.

## 4.12 Run Authentication Tests

```powershell
python manage.py test accounts
```

## 4.13 Important Deployment Note

Django's development server is intended for development and testing.

Production deployment requires a production-grade application server, HTTPS, secure environment configuration, database permissions, static-file configuration, logging, and backups.

---

# 5. User Guide

## 5.1 Accessing the Portal

Open the portal URL provided by the administrator.

Enter the assigned username and password.

Users must authenticate before accessing the dashboard and analytics pages.

## 5.2 Main Dashboard

The main dashboard provides an overview of business performance.

Users can review:

- Gross sales.
- Discounts.
- Net sales.
- Total cost.
- Profit.
- Profit margin.
- Order count.
- Average order value.
- Customer purchasing activity.
- Payment performance.

Charts provide a visual summary of business performance.

## 5.3 Analytics Overview

The analytics overview page provides access to the six detailed analytical modules.

Users can select the relevant analytical section to explore business performance in greater detail.

## 5.4 Charts and Tables

Charts provide interactive visual comparisons and tooltips.

Tables provide supporting numerical details.

Users should use both visualizations and tables when interpreting analytical results.

## 5.5 Navigation

The main navigation allows users to move between the dashboard and analytics sections.

The analytics overview provides links to the detailed analysis pages.

## 5.6 Logging Out

Use the Sign Out option in the portal navigation.

Always log out when using a shared computer.

## 5.7 Administration

Only authorized staff should access Django administration.

Normal portal users should use the dashboard and analytical pages.

---

# 6. Testing and Validation

## 6.1 Django Application Checks

The following checks were completed:

- Django system checks.
- Database connectivity.
- URL routing.
- Migration checks.
- Portal page accessibility.

## 6.2 Authentication Testing

Eight authentication tests were implemented and passed.

The tests cover:

1. Login page accessibility.
2. Dashboard access restrictions.
3. Analytics access restrictions.
4. Valid user login.
5. Authenticated dashboard access.
6. Authenticated analytics access.
7. Invalid credentials.
8. Admin access restrictions.

## 6.3 Analytics Validation

The analytical services were checked for:

- Sales totals.
- Customer counts.
- Product category totals.
- Regional results.
- Discount margin values.
- Order-status counts.
- Payment-status counts.

## 6.4 Financial Validation

| Metric | Verified Value |
|---|---:|
| Gross sales | ₹103,762,798.70 |
| Discounts | ₹5,977,453.49 |
| Net sales | ₹97,785,345.21 |
| Total cost | ₹75,605,175.12 |
| Profit | ₹22,180,170.09 |
| Profit margin | 22.68% |

The payment reconciliation difference remains documented at -₹0.46.

## 6.5 Database Validation

Verified record counts:

| Table | Records |
|---|---:|
| regions | 10 |
| customers | 5,000 |
| products | 500 |
| employees | 100 |
| orders | 20,000 |
| order_items | 49,963 |
| payments | 20,000 |

## 6.6 Functional Validation

The following eight portal URLs were tested:

- Main dashboard.
- Analytics overview.
- Sales analysis.
- Customer analytics.
- Product analysis.
- Regional and employee performance.
- Profitability analysis.
- Order and payment analysis.

Authentication and administrator access restrictions were also tested.

---

# 7. Security and Access Control

## 7.1 Authentication

The portal uses Django's built-in authentication framework.

Users must log in before accessing protected dashboard and analytics pages.

## 7.2 User Types

### Normal User

A normal user can:

- Log in to the portal.
- Access the main dashboard.
- Access analytical pages.
- View business insights.

A normal user cannot access Django administration without staff privileges.

### Administrator

An authorized administrator can:

- Access Django administration.
- Create and manage user accounts.
- Edit user details.
- Activate or deactivate users.
- Manage administrative permissions.

## 7.3 Security Controls

Implemented or reviewed controls include:

- Login-protected views.
- CSRF protection.
- POST-based logout.
- Environment-based Django secret key.
- Environment-based debug configuration.
- Configurable allowed hosts.
- HTTP-only session cookies.
- Production HTTPS security configuration.

## 7.4 Credential Management

Passwords must not be stored in source code or shared documentation.

The `.env` file must remain private.

Administrator credentials must be handed over through a secure channel.

## 7.5 Production Security Requirements

Before deployment:

- Disable Django DEBUG mode.
- Configure HTTPS.
- Enable secure cookies.
- Configure allowed hosts.
- Use least-privilege database permissions.
- Configure database backups.
- Review application logs.
- Keep Python and Django dependencies updated.
- Protect administrative credentials.

---

# 8. Known Limitations and Future Enhancements

## 8.1 Deployment

The portal has been implemented and tested in a local development environment.

Production hosting and deployment are separate activities.

## 8.2 Chart Dependencies

Chart.js is loaded through a CDN.

A production environment should consider dependency version pinning and reliable static asset hosting.

## 8.3 Database Management

The existing business tables are unmanaged by Django.

Schema changes must be carefully planned and managed independently.

## 8.4 Financial Reconciliation

The payment total is ₹97,785,344.75.

Net sales are ₹97,785,345.21.

The difference is -₹0.46.

This difference remains documented for transparency.

## 8.5 Analytical Interpretation

Observed relationships between discounts and profit margins are descriptive associations.

They should not be interpreted as proof that discounts directly cause changes in profitability.

## 8.6 Future Enhancements

Potential improvements include:

- LLM-powered business insights.
- Natural-language analytics queries.
- Automated business performance summaries.
- AI-assisted sales and profitability analysis.
- Enhanced report export functionality.
- Production deployment.
- Monitoring and operational logging.

These are future enhancements and should not be represented as completed Phase 11 functionality.

---

# 9. Project Handover

## 9.1 Project Deliverables

Phase 11 delivered:

1. Django project configuration.
2. MySQL database integration.
3. Business metrics service layer.
4. Main BI dashboard.
5. Six detailed analytics pages.
6. Interactive Chart.js visualizations.
7. User authentication.
8. Protected dashboard and analytics routes.
9. Django administrator interface.
10. Authentication tests.
11. Database and financial validation.
12. Technical and operational documentation.

## 9.2 Main Project Location

```text
business-analytics-project/
└── django_portal/
```

## 9.3 Important Files

| File | Purpose |
|---|---|
| config/settings.py | Django configuration |
| config/urls.py | Main URL routing |
| analytics/services/data_access.py | Database access utilities |
| analytics/services/metrics.py | Business KPI calculations |
| analytics/services/validation.py | Metric validation |
| analytics/services/analytics_queries.py | Detailed analytical queries |
| analytics/views.py | Analytics page views |
| dashboard/views.py | Main dashboard logic |
| accounts/tests.py | Authentication tests |
| templates/base.html | Shared page layout |
| static/css/style.css | Portal styling |
| static/js/analytics.js | Reusable analytics chart rendering |
| requirements.txt | Python dependencies |
| .env.example | Environment configuration reference |

## 9.4 Operational Instructions

To run the portal:

1. Open `django_portal/`.
2. Activate the virtual environment.
3. Install dependencies if required.
4. Configure `.env`.
5. Ensure MySQL is running.
6. Run Django checks.
7. Apply required Django migrations.
8. Start the development server.
9. Open the portal in a browser.

## 9.5 Handover Security

Do not include the following in the project handover document:

- Database passwords.
- Django secret key.
- Administrator passwords.
- Private environment variables.

Share credentials separately through a secure channel.

## 9.6 Outstanding Roadmap

**Phase 12 — LLM-Powered Business Insights**

Planned work:

- LLM integration.
- AI-generated business insights.
- Natural-language business questions.
- Automated analytical summaries.
- AI-powered insight integration into the existing portal.

**Phase 13 — Final Integration and Presentation**

Planned work:

- Complete project integration.
- End-to-end validation.
- Final documentation review.
- Portfolio presentation.
- Interview and project demonstration preparation.

## 9.7 Phase 11 Completion Statement

Phase 11 established a Django-based Business Intelligence Portal connected to the existing MySQL business database.

The portal provides a centralized business dashboard, six detailed analytical modules, interactive visualizations, user authentication, administrator access, and automated authentication testing.

The existing business tables were preserved.

The implementation and authentication stages have been completed, and the consolidated documentation serves as the technical and operational handover reference.

---

**End of Phase 11 Documentation**

**Project:** AI-Powered Business Intelligence and Customer Analytics Platform  
**Phase:** 11 — Django BI Portal  
**Status:** Implementation and authentication completed; consolidated documentation prepared.

---

## Current Deployment and Teacher Feedback Updates

**Last updated:** December 2026

This section documents the current showcase implementation. Earlier sections describe the original Phase 11 development architecture and should be read as historical project documentation.

### Current hosting architecture

- The Django portal is hosted on Render.
- The production Django database is Neon PostgreSQL.
- Gunicorn serves the Django application.
- WhiteNoise serves collected static files.
- Production configuration is maintained through Render environment variables.
- The original MySQL business database remains separate and is not modified by the CSV Analyzer.
- Power BI, Python and Ollama integration remains a separate project component.

**Production portal:** https://business-analytics-capstone-showcase.onrender.com/

**CSV Analyzer:** https://business-analytics-capstone-showcase.onrender.com/data-analyzer/

### Public demo account

The showcase provides a shared standard-user account:

- Username: `admec_capstone`
- Password: `AdmecDemo-2026!Portal`
- Account type: Normal authenticated user
- Staff access: Disabled
- Superuser access: Disabled

The account is created or updated through the `accounts.0001_create_demo_account` data migration. The migration reads its password from the `DEMO_ACCOUNT_PASSWORD` environment variable. Configure this variable before applying migrations in a new environment.

The demo account is intended for public showcase access. Do not use it for private or sensitive information.

### CSV Analyzer updates

The CSV Analyzer is a login-protected, general-purpose CSV analysis module.

Its current functionality includes:

- CSV file validation and upload.
- Encoding and delimiter detection.
- Dataset profiling and descriptive statistics.
- Automatic whitespace trimming.
- Automatic removal of exact duplicate rows.
- Missing-value and possible-outlier reporting.
- Numeric and categorical exploratory analysis.
- Interactive charts.
- Download of the analyzed CSV as `analyzed_dataset.csv`.
- Downloadable text analysis reports.

Cleaning is performed automatically by the backend. Missing values are not automatically imputed, and possible outliers are not automatically removed. The original uploaded file is preserved separately from the analyzed output.

Upload limits are 10 MB, 100,000 rows and 200 columns. Temporary uploads are eligible for cleanup after two hours; cleanup is triggered by subsequent requests rather than a background scheduler. Users should download their results before their session expires.

### Capstone dataset download

The dashboard provides a downloadable sample dataset archive:

`django_portal_deployment/static/datasets/business_analytics_dataset.zip`

The archive contains seven related CSV files with 95,573 records in total:

- Customers: 5,000
- Products: 500
- Employees: 100
- Regions: 10
- Orders: 20,000
- Order items: 49,963
- Payments: 20,000

All original table columns are retained in the downloadable sample dataset. The archive is a separate project asset and does not replace or modify the original MySQL database or the production Django database.

### Production environment configuration

The Render service uses environment variables for configuration, including:

- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG`
- `DJANGO_ALLOWED_HOSTS`
- `CSRF_TRUSTED_ORIGINS`
- `NEON_DATABASE_URL`
- `DEMO_ACCOUNT_PASSWORD`

Actual secret keys and database connection strings must remain private and must never be committed to the repository.

The production build command applies Django migrations. The demo-account password variable must be configured in Render before a deployment that applies the demo-account migration.
