
"""Test sales analytics API endpoints."""

import sqlite3
from collections.abc import Iterator

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from backend import sales
from backend.cache import clear_cache


@pytest.fixture(name="client")
def sales_client(
    monkeypatch: pytest.MonkeyPatch,
) -> Iterator[TestClient]:
    """Create a test client with a temporary in-memory database."""

    def test_connection() -> sqlite3.Connection:
        """Create a database containing sample sales records."""
        conn = sqlite3.connect(":memory:")
        conn.row_factory = sqlite3.Row

        conn.execute("""
            CREATE TABLE sales (
                order_id TEXT,
                order_date TEXT,
                sales REAL
            )
        """)

        conn.executemany(
            "INSERT INTO sales VALUES (?, ?, ?)",
            [
                ("A001", "2017-01-01", 100.0),
                ("A001", "2017-01-01", 50.0),
                ("A002", "2017-02-01", 200.0),
            ],
        )

        conn.commit()
        return conn

    monkeypatch.setattr(
        sales, "get_connection", test_connection
    )

    clear_cache()

    app = FastAPI()
    app.include_router(sales.router)

    with TestClient(app) as test_client:
        yield test_client

    clear_cache()


def test_sales_summary(client: TestClient) -> None:
    """Test total revenue, order count, and average order value."""
    response = client.get("/sales/summary")

    assert response.status_code == 200

    data = response.json()

    assert data["total_revenue"] == 350.0
    assert data["total_orders"] == 2
    assert data["average_order_value"] == 175.0


def test_date_filter(client: TestClient) -> None:
    """Test filtering sales by date range."""
    response = client.get(
        "/sales/summary",
        params={
            "start_date": "2017-01-01",
            "end_date": "2017-01-31",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_revenue"] == 150.0
    assert data["total_orders"] == 1


def test_monthly_revenue(client: TestClient) -> None:
    """Test monthly revenue aggregation."""
    response = client.get("/sales/monthly")

    assert response.status_code == 200

    assert response.json() == [
        {"month": "2017-01", "revenue": 150.0},
        {"month": "2017-02", "revenue": 200.0},
    ]


def test_invalid_dates(client: TestClient) -> None:
    """Test validation of an invalid date range."""
    response = client.get(
        "/sales/summary",
        params={
            "start_date": "2017-12-31",
            "end_date": "2017-01-01",
        },
    )

    assert response.status_code == 400


def test_sales_cache(
    client: TestClient,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify repeated requests use cached results."""
    first_response = client.get("/sales/summary")

    assert first_response.status_code == 200

    def fail_connection() -> sqlite3.Connection:
        """Fail if the cached request accesses the database."""
        raise AssertionError("Database should not be queried.")

    monkeypatch.setattr(
        sales, "get_connection", fail_connection
    )

    second_response = client.get("/sales/summary")

    assert second_response.status_code == 200
    assert second_response.json() == first_response.json()
