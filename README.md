
# E-commerce Sales Analytics Dashboard

An interactive retail sales analytics dashboard using
FastAPI, SQLite, and Streamlit.

## Project Overview

This application helps users explore sales trends and
product performance using interactive visualizations.

## Dataset

The project uses the Sample Superstore dataset.

The cleaned dataset contains:

- 9,994 sales records
- 5,009 unique orders
- 1,862 unique products
- 3 product categories

The cleaned dataset is available at:

`data/sales_cleaned.csv`

The raw Sample Superstore CSV can be obtained from:

https://gist.github.com/mateuszdorobek

Save the original CSV as `data/sales.csv`.

## Sales & Revenue Analytics

- Total revenue
- Total orders
- Average order value
- Monthly revenue trends
- Interactive date range filtering
- Monthly revenue data table
- Input validation and error handling
- API response caching

## Product Analytics

- Overall revenue, product count, and units sold
- Revenue and sales quantity by category
- Top-performing products ranked by revenue
- Low-performing products ranked by revenue
- Interactive category and product count filters
- CSV export
- API response caching
- Input validation and automated testing

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | /health | API health status |
| GET | /sales/summary | Sales and order statistics |
| GET | /sales/monthly | Monthly revenue trends |
| GET | /products/summary | Product performance summary |
| GET | /products/categories | Category performance |
| GET | /products/top | Highest-revenue products |
| GET | /products/low-performing | Lowest-revenue products |

## Application Architecture

Streamlit sends HTTP requests to the FastAPI server.
FastAPI queries the SQLite database and returns JSON
responses. Streamlit displays the results using
metrics, charts, tables, and interactive filters.

## Caching Strategy

Both analytics modules use cachetools TTLCache.

- Sales cache capacity: 100 entries
- Product cache capacity: 128 entries
- TTL: 60 seconds
- Cache keys include query parameters that affect results.
- Repeated requests reuse cached responses.
- Thread locks protect cache access.

The application uses read-only analytics queries.
Cached responses expire automatically after 60 seconds.

If the database is reinitialized, restart the API
server to clear existing cached responses.

## Setup and Running Instructions

Clone the repository:

```bash
git clone https://github.com/Ivy1470/ecommerce-analytics.git
cd ecommerce-analytics
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Optional: regenerate the cleaned dataset from the raw CSV.

```bash
python data_cleaning.py
```

Initialize the SQLite database:

```bash
python -m backend.init_db
```

Start the FastAPI backend:

```bash
python -m uvicorn backend.main:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

In a separate terminal, activate the virtual environment
and start Streamlit:

```bash
source .venv/bin/activate
python -m streamlit run frontend/app.py
```

Open the local URL displayed in the terminal.

Use the sidebar to navigate between Sales Analytics
and Product Analytics.

## Testing

Initialize the database before running all tests.

Run all tests:

```bash
python -m pytest -v
```

Run sales analytics tests:

```bash
python -m pytest tests/test_sales.py -v
```

Run product analytics tests:

```bash
python -m pytest tests/test_product_analytics.py -v
```

Testing results:

- Sales Analytics: 5 tests passed
- Product Analytics: 12 tests passed
- Total: 17 tests passed

## Individual Contributions

### Ruixi Yang (Ivy1470)

Branch: feature/sales-analytics

- Dataset preparation and data cleaning
- Sales and revenue analysis API
- Monthly revenue aggregation
- Date range filtering
- Sales analytics Streamlit page
- Sales API caching
- Input validation and error handling
- Shared cache and API integration
- Five automated tests in tests/test_sales.py

### minyu2005

Branch: feature/product-analytics

- Shared project structure
- SQLite database setup and data ingestion
- Product analytics API
- Category performance analysis
- Top and low-performing product rankings
- Product analytics Streamlit page
- Product API caching
- Twelve automated test cases in
  tests/test_product_analytics.py

## GitHub Collaboration

Both team members developed features on separate
branches, committed their work, and used pull requests
and peer reviews to integrate their contributions.

## Limitations

- The dataset contains historical sample retail data.
- The results do not represent real-time sales.
- The application provides descriptive analysis
  rather than future sales predictions.
- Product rankings measure historical revenue,
  not overall profitability or product quality.

