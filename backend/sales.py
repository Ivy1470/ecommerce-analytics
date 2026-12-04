
"""Provide API endpoints for sales and revenue analysis."""

import sqlite3
from contextlib import closing
from datetime import date
from typing import Any

from fastapi import APIRouter, HTTPException

from backend.cache import get_cached, set_cached
from backend.database import get_connection


router = APIRouter(prefix="/sales", tags=["Sales"])


def validate_dates(
    start_date: date | None,
    end_date: date | None,
) -> None:
    """Validate the selected date range."""

    if start_date and end_date and start_date > end_date:
        raise HTTPException(
            status_code=400,
            detail="Start date must be before or equal to end date.",
        )


def build_filters(
    start_date: date | None,
    end_date: date | None,
) -> tuple[str, list[str]]:
    """Build SQL filters for the selected dates."""

    conditions: list[str] = []
    params: list[str] = []

    if start_date:
        conditions.append("order_date >= ?")
        params.append(start_date.isoformat())

    if end_date:
        conditions.append("order_date <= ?")
        params.append(end_date.isoformat())

    where_clause: str = ""

    if conditions:
        where_clause = "WHERE " + " AND ".join(conditions)

    return where_clause, params


@router.get("/summary")
def get_sales_summary(
    start_date: date | None = None,
    end_date: date | None = None,
) -> dict[str, Any]:
    """Return total revenue, orders, and average order value."""

    validate_dates(start_date, end_date)

    cache_key: str = f"sales:summary:{start_date}:{end_date}"
    cached = get_cached(cache_key)

    if cached is not None:
        return dict(cached)

    where_clause, params = build_filters(start_date, end_date)

    query: str = f"""
        SELECT
            COALESCE(SUM(sales), 0) AS total_revenue,
            COUNT(DISTINCT order_id) AS total_orders
        FROM sales
        {where_clause}
    """

    try:
        with closing(get_connection()) as conn:
            row = conn.execute(query, params).fetchone()

    except sqlite3.Error as exc:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve sales summary.",
        ) from exc

    total_revenue: float = float(row["total_revenue"])
    total_orders: int = int(row["total_orders"])

    average_order_value: float = (
        total_revenue / total_orders
        if total_orders > 0
        else 0.0
    )

    result: dict[str, Any] = {
        "total_revenue": round(total_revenue, 2),
        "total_orders": total_orders,
        "average_order_value": round(average_order_value, 2),
    }

    set_cached(cache_key, result)

    return result


@router.get("/monthly")
def get_monthly_revenue(
    start_date: date | None = None,
    end_date: date | None = None,
) -> list[dict[str, Any]]:
    """Return monthly revenue for the selected date range."""

    validate_dates(start_date, end_date)

    cache_key: str = f"sales:monthly:{start_date}:{end_date}"
    cached = get_cached(cache_key)

    if cached is not None:
        return list(cached)

    where_clause, params = build_filters(start_date, end_date)

    query: str = f"""
        SELECT
            strftime('%Y-%m', order_date) AS month,
            ROUND(SUM(sales), 2) AS revenue
        FROM sales
        {where_clause}
        GROUP BY month
        ORDER BY month
    """

    try:
        with closing(get_connection()) as conn:
            rows = conn.execute(query, params).fetchall()

    except sqlite3.Error as exc:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve monthly revenue.",
        ) from exc

    result: list[dict[str, Any]] = [
        {
            "month": row["month"],
            "revenue": row["revenue"],
        }
        for row in rows
    ]

    set_cached(cache_key, result)

    return result
