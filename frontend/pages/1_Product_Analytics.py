import os
from typing import Any

import pandas as pd
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

st.set_page_config(
    page_title="Product Analytics",
    page_icon="📊",
    layout="wide"
)


def fetch_data(
    endpoint: str,
    params: dict[str, Any] | None = None
) -> Any:
    response = requests.get(
        f"{API_URL}{endpoint}",
        params=params,
        timeout=10
    )
    response.raise_for_status()
    return response.json()


st.title("Product Analytics Dashboard")
st.caption(
    "Explore product performance, revenue, "
    "sales quantity, and category insights."
)

try:
    summary = fetch_data("/products/summary")
    categories = pd.DataFrame(
        fetch_data("/products/categories")
    )

    st.sidebar.header("Product Filters")

    selected_category = st.sidebar.selectbox(
        "Category",
        ["All Categories"] +
        categories["category"].tolist()
    )

    limit = st.sidebar.slider(
        "Number of Products",
        min_value=5,
        max_value=50,
        value=10
    )

    params: dict[str, Any] = {"limit": limit}

    if selected_category != "All Categories":
        params["category"] = selected_category

    top_products = pd.DataFrame(
        fetch_data("/products/top", params)
    )

    low_products = pd.DataFrame(
        fetch_data("/products/low-performing", params)
    )

except requests.RequestException as error:
    st.error(f"Unable to connect to the API: {error}")
    st.info("Please make sure the FastAPI server is running.")
    st.stop()

st.subheader("Overall Performance")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"${summary['total_sales']:,.2f}"
)

col2.metric(
    "Total Products",
    f"{summary['total_products']:,}"
)

col3.metric(
    "Units Sold",
    f"{summary['total_quantity']:,}"
)

col4.metric(
    "Categories",
    summary["total_categories"]
)

st.divider()

st.subheader("Category Performance")

left, right = st.columns(2)

with left:
    st.markdown("**Revenue by Category**")
    st.bar_chart(
        categories.set_index("category")["total_sales"]
    )

with right:
    st.markdown("**Units Sold by Category**")
    st.bar_chart(
        categories.set_index("category")["total_quantity"]
    )

st.dataframe(
    categories,
    hide_index=True,
    use_container_width=True
)

st.divider()

st.subheader("Top Performing Products")
st.caption(f"Selected category: {selected_category}")

if not top_products.empty:
    st.bar_chart(
        top_products,
        x="product_name",
        y="total_sales",
        horizontal=True
    )

    st.dataframe(
        top_products,
        hide_index=True,
        use_container_width=True
    )

    st.download_button(
        label="Download Top Products CSV",
        data=top_products.to_csv(index=False),
        file_name="top_products.csv",
        mime="text/csv"
    )
else:
    st.info("No products found.")

st.divider()

st.subheader("Low-performing Products")
st.caption(
    "Products with the lowest total revenue "
    "for the selected category."
)

if not low_products.empty:
    st.dataframe(
        low_products,
        hide_index=True,
        use_container_width=True
    )

    st.download_button(
        label="Download Low-performing Products CSV",
        data=low_products.to_csv(index=False),
        file_name="low_performing_products.csv",
        mime="text/csv"
    )
else:
    st.info("No products found.")
