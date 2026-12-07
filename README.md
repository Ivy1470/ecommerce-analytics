# ecommerce-analytics
An interactive e-commerce sales analytics dashboard using FastAPI, SQLite, and Streamlit.

## Product Analytics

The Product Analytics module helps users explore product
performance and identify high- and low-revenue products.

### Features

- Overall revenue, product count, and units sold
- Revenue and sales quantity by category
- Top-performing products ranked by revenue
- Low-performing products ranked by revenue
- Interactive category and product count filters
- CSV export for product analysis results
- API response caching
- Input validation and automated testing

### Dataset

The cleaned sales dataset contains:

- 9,994 sales records
- 5,009 unique orders
- 1,862 unique products
- 3 product categories

### Product Analytics API

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | /products/summary | Product performance summary |
| GET | /products/categories | Category performance |
| GET | /products/top | Highest-revenue products |
| GET | /products/low-performing | Lowest-revenue products |

### Running the Application

Install dependencies:

```bash
pip install -r requirements.txt
```

Initialize the SQLite database:

```bash
python -m backend.init_db
```

Start the FastAPI backend:

```bash
python -m uvicorn backend.main:app --reload
```

In a separate terminal, start the Streamlit frontend:

```bash
python -m streamlit run frontend/app.py
```

Open Product Analytics from the sidebar.

### Testing

```bash
python -m pytest tests/test_product_analytics.py -v
```

All 12 product analytics tests passed during local testing.
Tests cover API responses, category filtering, product limits,
revenue sorting, input validation, and summary statistics.

