# Phase 12 — AI-Powered Business Intelligence & Customer Analytics Platform

## 1. Project Overview

Phase 12 implements an AI-powered business intelligence layer on top of the existing Business Intelligence & Customer Analytics Platform.

The objective was to integrate a free, locally running Large Language Model (LLM) with the existing Python analytics services and Django BI Portal, while retaining Power BI as the primary visual reporting tool.

The implementation uses Python for verified business calculations and deterministic business question answering. Ollama with Qwen3:0.6B provides optional natural-language explanations of analytical results.

No paid LLM API or cloud AI service is required.

### Main objectives

- Integrate a locally running AI model.
- Reuse existing Python business metrics and analytics services.
- Generate structured business insight briefs.
- Provide natural-language answers to supported business questions.
- Display verified metrics and AI explanations in the existing Django portal.
- Preserve existing Power BI reports and dashboards.
- Maintain the existing MySQL business database without creating or modifying business tables.
- Apply basic local AI and application security controls.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Operating system | Windows |
| Programming language | Python 3.14.5 |
| Web framework | Django 5.2.19 |
| Database | MySQL |
| Local AI runtime | Ollama 0.40.16 |
| AI model | Qwen3:0.6B |
| AI API | Ollama local HTTP API |
| BI visualization | Power BI |
| Web frontend | HTML, CSS, JavaScript |
| Charts | Chart.js |
| Development environment | VS Code |
| Python environment | `.venv` |

### AI model configuration

| Setting | Configuration |
|---|---|
| Model | `qwen3:0.6b` |
| Runtime | Ollama |
| API address | `http://127.0.0.1:11434` |
| Inference | CPU |
| Context length | 2048 |
| Maximum configured output | 256 tokens |
| Thinking mode | Disabled for application requests |
| External paid API | Not used |

The smaller model was selected as a practical compromise for the available computer memory (4 GB RAM).

## 3. Overall Architecture

The AI functionality follows this architecture:

**MySQL Database → Python Analytics Services → Verified Business Context → AI Insight Builder → Ollama → Django BI Portal**

Power BI remains available for interactive reporting and visualization.

### Component responsibilities

**MySQL**
- Stores the existing business data.
- Supplies the source records used by the analytics services.
- Remains the existing system of record.

**Python Analytics**
- Calculates business metrics.
- Validates analytical results.
- Builds business insight briefs.
- Answers supported business questions using deterministic logic.

**Ollama and Qwen3:0.6B**
- Receives aggregate business context.
- Generates optional natural-language explanations.
- Does not independently calculate or verify official business metrics.

**Django BI Portal**
- Displays verified metrics.
- Displays business observations and recommendations.
- Provides the business question-and-answer interface.
- Provides an optional AI explanation feature.
- Uses the existing authentication system.

**Power BI**
- Continues to provide business dashboards and visual analysis.
- Is not replaced by the AI implementation.

## 4. Existing Business Database

The implementation reuses the existing MySQL database:

`business_analytics`

The seven existing business tables are:

| Table | Records |
|---|---:|
| regions | 10 |
| customers | 5,000 |
| products | 500 |
| employees | 100 |
| orders | 20,000 |
| order_items | 49,963 |
| payments | 20,000 |
| **Total** | **95,573** |

These existing tables were not recreated or modified as part of Phase 12.

The Django business models continue to use `managed = False`.

The analytics migration `0001_initial` records Django model state. Its SQL operations were verified as no-ops for the unmanaged business tables.

## 5. Implementation Stages

### Stage 12.1 — Local LLM Setup and Environment Configuration

**Objective:** Install and verify a free local AI runtime.

Completed work:

- Installed Ollama.
- Verified the Ollama installation.
- Downloaded `qwen3:0.6b`.
- Verified the model using the Ollama CLI.
- Tested local model generation.
- Verified the local API endpoint.
- Confirmed the Ollama service listens on `127.0.0.1:11434`.
- Configured application requests to disable model thinking mode.

**Result:** Local AI inference works without a paid API.

### Stage 12.2 — Python and Business Context Integration

**Objective:** Prepare verified business metrics for AI-assisted analysis.

Created:

`django_portal/analytics/services/ai_context.py`

Implemented:

- `build_ai_business_context()`
- `build_ai_business_context_json()`

The context includes:

- Metadata and generation timestamp.
- Verified business metrics.
- Interpretation rules.
- Analytical limitations.

The existing `get_business_metrics()` service was reused.

No customer-level personal information was added to the AI context.

**Result:** Structured aggregate business context is available to the AI services.

### Stage 12.3 — Python-to-Ollama Integration

**Objective:** Connect Django's Python services to the local Ollama API.

Created:

`django_portal/analytics/services/ai_insights.py`

Implemented:

- `check_ollama_connection()`
- `generate_business_summary()`

Integration details:

- Uses the local Ollama chat API.
- Uses `qwen3:0.6b`.
- Uses a configured context length of 2048.
- Limits generated output to 256 tokens.
- Disables thinking mode for application requests.
- Handles connection and model errors.

The model was tested through the Python integration.

**Result:** Python can communicate with the local AI model and receive generated explanations.

### Stage 12.4 — AI-Powered Business Insights

**Objective:** Combine verified Python analytics with optional AI explanations.

Created:

`django_portal/analytics/services/ai_insight_builder.py`

Implemented:

- `build_business_insight_brief()`
- `generate_ai_insight_explanation()`

The business insight brief contains:

- Verified business metrics.
- Analytical observations.
- Business recommendations.
- Limitations and interpretation notes.

Python remains responsible for calculating and verifying business metrics.

The AI-generated explanation is kept separate from the verified analytical results.

**Result:** The platform can prepare a structured business insight brief and request a natural-language explanation from Ollama.

### Stage 12.5 — Natural-Language Business Q&A

**Objective:** Allow users to ask supported business questions in ordinary language.

Created:

`django_portal/analytics/services/ai_qa.py`

Implemented:

`answer_business_question()`

Supported business topics include:

- Gross sales.
- Net sales.
- Total cost.
- Profit.
- Profit margin.
- Total orders.
- Average order value.
- Units sold.
- Purchasing customers.
- Total payment amount.
- Successful payment amount.
- Payment success rate.
- Payment variance.
- Payment records not marked successful.

Additional behavior:

- Rejects empty questions.
- Rejects questions longer than 500 characters.
- Handles ambiguous sales questions by asking for clarification.
- Returns a safe response for unsupported questions.
- Uses verified Python metrics rather than model-generated calculations.

This Q&A service is deterministic and does not generate SQL or execute model-generated code.

**Result:** Users can ask supported business questions and receive answers based on verified metrics.

### Stage 12.6 — Power BI and Django Integration

**Objective:** Integrate AI features into the existing Django BI Portal.

No new Django application was created.

Updated:

- `django_portal/analytics/views.py`
- `django_portal/analytics/urls.py`
- `django_portal/templates/analytics/overview.html`
- `django_portal/static/css/style.css`

Created:

`django_portal/templates/analytics/ai_insights.html`

The AI Insights page includes:

1. Verified business metrics.
2. Business observations.
3. Business recommendations.
4. Natural-language business Q&A.
5. Optional AI-generated explanations.
6. Error handling and limitations.

The existing analytics overview page links to the AI Insights page.

The existing login protection was retained.

The AI Insights page was tested for:

- Authenticated access.
- Business question submission.
- AI explanation generation.
- Ollama failure handling.
- Preservation of verified metrics when Ollama is unavailable.

Five AI Insights tests passed.

**Result:** AI functionality is integrated into the existing Django portal without replacing the existing dashboard or Power BI reports.

### Stage 12.7 — Testing, Security and Final Documentation

**Objective:** Verify the final implementation and document the completed phase.

Completed checks:

- Django system check.
- Full Django test suite.
- Migration consistency check.
- Analytics migration verification.
- Migration execution plan verification.
- Ollama local network binding verification.
- Git ignore configuration.

Final verification results are recorded in Section 10.

**Result:** All 13 Django tests passed, no pending migrations were found, and the final security configuration checks were completed.

## 6. Verified Business Metrics

The following values are the verified results from the existing business analytics dataset.

| Metric | Verified value |
|---|---:|
| Gross sales | ₹103,762,798.70 |
| Total discounts | ₹5,977,453.49 |
| Net sales | ₹97,785,345.21 |
| Total cost | ₹75,605,175.12 |
| Profit | ₹22,180,170.09 |
| Profit margin | 22.68% |
| Total orders | 20,000 |
| Average order value | ₹4,889.27 |
| Units sold | 150,148 |
| Order line items | 49,963 |
| Purchasing customers | 4,919 |
| Total payment records | 20,000 |
| Total payment amount | ₹97,785,344.75 |
| Successful payment amount | ₹78,940,396.04 |
| Successful payment records | 16,105 |
| Payment success rate | 80.53% |
| Payment variance | -₹0.46 |

### Payment reconciliation

Payment variance is calculated as:

`Total payment amount - Net sales`

The recorded payment amount is ₹0.46 lower than net sales.

This small difference is retained and reported rather than silently adjusted.

### Payment status interpretation

There are 3,895 payment records not marked successful.

This includes:

- Pending payments.
- Failed payments.
- Refunded payments.

These records must not all be described as failed payments.

## 7. Business Observations and Analytical Limitations

### Discount and profit margin relationship

The observed profit margins by discount band are:

| Discount | Profit margin |
|---|---:|
| 0% | 27.14% |
| 5% | 23.13% |
| 10% | 19.09% |
| 15% | 14.58% |
| 20% | 8.99% |

The observed margin decreases across the discount bands.

This is an association in the available dataset and does not establish that discounts alone caused the change.

### Historical comparison

The verified metrics describe the available dataset.

No historical comparison should be claimed unless a separate historical analysis has been performed.

### AI explanation limitations

The selected Qwen3:0.6B model has limited reasoning capability.

During testing, some early generated explanations included unsupported claims, such as sales increasing or profitability improving.

The implementation therefore treats AI explanations as supplementary text, not as verified analytical conclusions.

Python-generated metrics and business insight briefs remain the source of truth.

## 8. Security and Responsible AI Controls

The following controls were implemented or verified:

### Local AI service

- Ollama is configured to listen on `127.0.0.1:11434`.
- The service was verified as listening on localhost.
- No external paid AI API is used.
- The Ollama port should not be exposed publicly.

### Business data

- The AI context uses aggregate business metrics.
- Customer-level personal information is not included in the AI context.
- No database credentials are intentionally included in AI prompts.

### Business Q&A

- Q&A answers are generated from verified Python metrics.
- The service does not execute model-generated SQL.
- The service does not execute model-generated Python code.
- Unsupported questions receive safe responses.
- Question length is limited to 500 characters.

### Django application

- Existing login protection is retained.
- AI Insights is protected by Django authentication.
- Ollama errors are handled without exposing raw exception details to users.
- Verified metrics remain available if the local AI service is unavailable.

### Git exclusions

A project-root `.gitignore` file was created and verified.

It excludes:

- `.env`
- `.env.*`
- `.venv/`
- `__pycache__/`
- `*.py[cod]`
- `db.sqlite3`
- `.pytest_cache/`
- `.coverage`

The `.env.example` exception allows a template containing placeholders to be committed.

Important: `.gitignore` does not remove secrets that may already have been committed to Git history. Repository history and deployment configuration require separate review before publication.

### Model and resource limitations

- The model runs locally using CPU inference.
- The available system memory is limited.
- Larger models may require reassessing system resources.
- The local model may produce inaccurate or incomplete explanations.
- Model output must be reviewed before being used in business decisions.

The model's license should be checked before redistributing the model or packaging it with another product.

## 9. Important Project Files

### AI services

| File | Responsibility |
|---|---|
| `django_portal/analytics/services/ai_context.py` | Builds structured business context |
| `django_portal/analytics/services/ai_insights.py` | Connects Python to Ollama |
| `django_portal/analytics/services/ai_insight_builder.py` | Builds verified insight briefs and AI explanations |
| `django_portal/analytics/services/ai_qa.py` | Answers supported business questions deterministically |

### Django integration

| File | Responsibility |
|---|---|
| `django_portal/analytics/views.py` | AI Insights view and request handling |
| `django_portal/analytics/urls.py` | AI Insights URL routing |
| `django_portal/analytics/tests.py` | AI Insights tests |
| `django_portal/dashboard/tests.py` | Dashboard and login page tests |
| `django_portal/templates/analytics/ai_insights.html` | AI Insights interface |
| `django_portal/templates/analytics/overview.html` | Analytics overview with AI Insights link |
| `django_portal/static/css/style.css` | Existing and AI Insights styling |

### Migration

`django_portal/analytics/migrations/0001_initial.py`

Records the Django model state for the existing unmanaged analytics models. The SQL migration operations were verified as no-ops.

### Project security configuration

`business-analytics-project/.gitignore`

Excludes local secrets, virtual environments, and generated Python files.

## 10. Final Testing and Verification Results

### Django system check

Command:

`python manage.py check`

Result:

`System check identified no issues (0 silenced).`

### Full Django test suite

Command:

`python manage.py test`

Final result:

- Tests discovered: 13
- Tests passed: 13
- Tests failed: 0

Result:

`Ran 13 tests in 14.846s`

`OK`

The temporary test database was destroyed after the test run.

### Migration consistency

Command:

`python manage.py makemigrations --check --dry-run`

Result:

`No changes detected`

### Analytics migration

Command:

`python manage.py showmigrations analytics`

Result:

`[X] 0001_initial`

### Pending migration plan

Command:

`python manage.py migrate --plan`

Result:

`No planned migration operations.`

### Ollama network binding

Command:

`Get-NetTCPConnection -State Listen -LocalPort 11434 | Select-Object LocalAddress, LocalPort, State`

Verified result:

- Local address: `127.0.0.1`
- Local port: `11434`
- State: `Listen`

### Git ignore

The root `.gitignore` was created and its contents were verified.

## 11. Known Limitations

1. Qwen3:0.6B is a small model and has limited reasoning ability.
2. AI-generated explanations may omit details or produce unsupported statements.
3. Python remains the source of truth for calculations and supported Q&A.
4. Unsupported business questions are not answered through unrestricted SQL or model-generated code.
5. No historical trend or causal claim is made without supporting analysis.
6. Local inference depends on the Ollama service and the computer's available resources.
7. The local AI model does not automatically provide production-grade privacy or security; access, data handling, and deployment configuration must still be controlled.
8. No paid API or cloud AI dependency is part of the implementation.

## 12. Final Project Status

Phase 12 implementation stages:

| Stage | Description | Status |
|---|---|---|
| 12.1 | Local LLM Setup and Environment Configuration | Completed |
| 12.2 | Python and Business Context Integration | Completed |
| 12.3 | Python-to-Ollama Integration | Completed |
| 12.4 | AI-Powered Business Insights | Completed |
| 12.5 | Natural-Language Business Q&A | Completed |
| 12.6 | Power BI and Django Integration | Completed |
| 12.7 | Testing, Security and Final Documentation | Final verification completed; documentation being recorded |

### Tableau note

The formal Tableau performance recording was skipped. This was an intentional documented omission and is not represented as completed.

### Overall platform

The final platform combines:

- MySQL for business data.
- Python for data processing and verified analytics.
- Power BI for interactive business reporting.
- Django for the authenticated BI portal.
- Ollama and Qwen3:0.6B for local AI-assisted explanations.
- Deterministic Python Q&A for supported business questions.

No additional Django application or business database table was required for Phase 12.

## 13. Conclusion

Phase 12 adds a local AI-assisted business intelligence layer to the existing Business Intelligence & Customer Analytics Platform.

The platform can display verified business metrics, prepare structured business insight briefs, answer supported natural-language business questions, and generate optional AI explanations.

The implementation prioritizes free local inference, reuse of existing analytics services, preservation of the MySQL database, and separation of verified Python calculations from AI-generated language.

## Power BI + Python + Ollama Integration

### Overview

A standalone Business Intelligence integration was developed using Python 3.12, MySQL, Ollama and Power BI Desktop.

This integration is maintained separately from the existing Django portal. The completed Django phases and their environments remain unchanged.

### Architecture

MySQL Business Database → Python 3.12 → KPI Calculations → Local Ollama (Qwen3:0.6b) → CSV Exports → Power BI Desktop

### Technologies Used

- Python 3.12
- PyMySQL
- python-dotenv
- pandas
- MySQL
- Ollama
- Qwen3:0.6b
- Power BI Desktop

### Python Integration

The standalone integration is located in:

`powerbi_ai_integration/`

Main script:

`export_powerbi.py`

The script:
1. Connects to the existing MySQL business database.
2. Calculates business KPIs using Python and SQL.
3. Retrieves sales, category, customer segment, product and status summaries.
4. Sends aggregate business metrics to the local Ollama API.
5. Exports calculated metrics and AI-generated insights as CSV files.

### Generated Datasets

| CSV file | Purpose |
|---|---|
| business_kpis.csv | Business KPI values |
| ai_insights.csv | AI-generated business insights |
| monthly_sales.csv | Monthly sales trend |
| category_performance.csv | Product category performance |
| customer_segments.csv | Customer segment analysis |
| top_products.csv | Top 10 products by sales |
| payment_status.csv | Payment status distribution |
| order_status.csv | Order status distribution |

### Power BI Reports

The Power BI project is saved as:

`AI_Business_Intelligence_Dashboard.pbix`

The report contains two pages:

**1. AI-Powered Business Intelligence Dashboard**
- Net Sales
- Total Profit
- Total Orders
- Profit Margin
- Purchasing Customers
- Average Order Value
- AI-generated business insights and recommendations

**2. Business Analysis**
- Monthly Sales Trend
- Sales by Product Category
- Sales by Customer Segment
- Top 10 Products by Sales
- Payment Status Distribution
- Order Status Distribution
- Customer Segment and Product Category slicers

### AI Integration

Ollama runs locally using the Qwen3:0.6b model.

Python calculates the numerical KPIs. The LLM generates explanatory insights and recommendations from aggregate business data. AI-generated text is advisory and should be reviewed rather than treated as the source of numerical truth.

### Refresh Procedure

1. Activate the standalone `.venv312` environment.
2. Run `python export_powerbi.py`.
3. Confirm that the CSV exports are generated.
4. Open the Power BI project.
5. Select Home → Refresh.
6. Save the updated `.pbix` file.

AI insights are regenerated when the Python script runs. They do not dynamically change in response to Power BI slicers.

### Important Project Separation

The Power BI integration is independent of the existing Django portal. It does not require changes to the completed Django project, its database configuration or its Python environment.

MySQL credentials are maintained locally in the `.env` file and must not be committed to version control.

### Project Outcome

A standalone AI-powered Business Intelligence workflow was successfully integrated with the existing business database. It combines Python-based KPI calculations, local LLM-generated insights and interactive Power BI reporting without requiring a paid LLM API.