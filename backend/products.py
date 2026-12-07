from typing import Any, Literal
from cachetools import cached
from backend.cache import product_cache, product_cache_lock

from fastapi import APIRouter, Query

from backend.database import get_connection

router = APIRouter(prefix="/products", tags=["Product Analytics"])


@router.get("/top")
@cached(cache=product_cache, key=lambda *args, **kwargs: ("top_products", args, tuple(sorted(kwargs.items()))), lock=product_cache_lock)
def top_products(
    limit: int = Query(default=10, ge=1, le=100),
    category: Literal["Furniture", "Office Supplies", "Technology"] | None = None
) -> list[dict[str, Any]]:
    conn = get_connection()

    try:
        query = """
            SELECT product_id, product_name, category,
                   ROUND(SUM(sales), 2) AS total_sales,
                   SUM(quantity) AS total_quantity
            FROM sales
        """

        params: list[Any] = []

        if category:
            query += " WHERE category = ?"
            params.append(category)

        query += """
            GROUP BY product_id, product_name, category
            ORDER BY total_sales DESC
            LIMIT ?
        """

        params.append(limit)

        rows = conn.execute(query, params).fetchall()
        return [dict(row) for row in rows]

    finally:
        conn.close()


@router.get("/categories")
@cached(cache=product_cache, key=lambda *args, **kwargs: ("category_revenue", args, tuple(sorted(kwargs.items()))), lock=product_cache_lock)
def category_revenue() -> list[dict[str, Any]]:
    conn = get_connection()

    try:
        rows = conn.execute("""
            SELECT category,
                   ROUND(SUM(sales), 2) AS total_sales,
                   SUM(quantity) AS total_quantity,
                   COUNT(DISTINCT product_id) AS product_count
            FROM sales
            GROUP BY category
            ORDER BY total_sales DESC
        """).fetchall()

        return [dict(row) for row in rows]

    finally:
        conn.close()


@router.get("/low-performing")
@cached(cache=product_cache, key=lambda *args, **kwargs: ("low_performing_products", args, tuple(sorted(kwargs.items()))), lock=product_cache_lock)
def low_performing_products(
    limit: int = Query(default=10, ge=1, le=100),
    category: Literal["Furniture", "Office Supplies", "Technology"] | None = None
) -> list[dict[str, Any]]:
    conn = get_connection()

    try:
        query = """
            SELECT product_id, product_name, category,
                   ROUND(SUM(sales), 2) AS total_sales,
                   SUM(quantity) AS total_quantity
            FROM sales
        """

        params: list[Any] = []

        if category:
            query += " WHERE category = ?"
            params.append(category)

        query += """
            GROUP BY product_id, product_name, category
            ORDER BY total_sales ASC
            LIMIT ?
        """

        params.append(limit)

        rows = conn.execute(query, params).fetchall()
        return [dict(row) for row in rows]

    finally:
        conn.close()


@router.get("/summary")
@cached(cache=product_cache, key=lambda *args, **kwargs: ("product_summary", args, tuple(sorted(kwargs.items()))), lock=product_cache_lock)
def product_summary(
    category: Literal["Furniture", "Office Supplies", "Technology"] | None = None
) -> dict[str, Any]:
    conn = get_connection()

    try:
        query = """
            SELECT COUNT(DISTINCT product_id) AS total_products,
                   COUNT(DISTINCT category) AS total_categories,
                   ROUND(COALESCE(SUM(sales), 0), 2) AS total_sales,
                   COALESCE(SUM(quantity), 0) AS total_quantity
            FROM sales
        """

        params: list[Any] = []

        if category:
            query += " WHERE category = ?"
            params.append(category)

        row = conn.execute(query, params).fetchone()
        return dict(row)

    finally:
        conn.close()
