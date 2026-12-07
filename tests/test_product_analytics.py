import pytest
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


@pytest.mark.parametrize("endpoint", [
    "/products/top",
    "/products/categories",
    "/products/summary",
    "/products/low-performing",
])
def test_endpoint_success(endpoint):
    response = client.get(endpoint)
    assert response.status_code == 200


@pytest.mark.parametrize("endpoint", [
    "/products/top",
    "/products/low-performing",
])
def test_product_filters(endpoint):
    response = client.get(
        endpoint,
        params={"category": "Technology", "limit": 5}
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 5
    assert all(
        item["category"] == "Technology"
        for item in data
    )


def test_top_products_order():
    response = client.get("/products/top?limit=10")
    assert response.status_code == 200
    sales = [item["total_sales"] for item in response.json()]
    assert sales == sorted(sales, reverse=True)


def test_low_products_order():
    response = client.get("/products/low-performing?limit=10")
    assert response.status_code == 200
    sales = [item["total_sales"] for item in response.json()]
    assert sales == sorted(sales)


@pytest.mark.parametrize("limit", [0, 101])
def test_invalid_limit(limit):
    response = client.get(f"/products/top?limit={limit}")
    assert response.status_code == 422


def test_invalid_category():
    response = client.get("/products/top?category=Invalid")
    assert response.status_code == 422


def test_summary():
    response = client.get("/products/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["total_products"] > 0
    assert data["total_sales"] > 0
    assert data["total_quantity"] > 0
    assert data["total_categories"] == 3
