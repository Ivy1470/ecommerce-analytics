
"""Display sales and revenue analytics in Streamlit."""

from datetime import date
from typing import Any

import pandas as pd
import requests
import streamlit as st


API_URL: str = "http://127.0.0.1:8000"


def fetch_data(
    endpoint: str,
    params: dict[str, str],
) -> Any:
    """Retrieve analytics data from the FastAPI server."""
    response: requests.Response = requests.get(
        f"{API_URL}{endpoint}",
        params=params,
        timeout=10,
    )

    response.raise_for_status()

    return response.json()


def main() -> None:
    """Render the sales analytics dashboard."""

    st.title("Sales & Revenue Analysis")

    st.write(
        "Explore total revenue, order statistics, "
        "and monthly sales trends."
    )

    st.sidebar.header("Date Range Filter")

    start_date = st.sidebar.date_input(
        "Start Date",
        value=date(2014, 1, 1),
    )

    end_date = st.sidebar.date_input(
        "End Date",
        value=date(2017, 12, 31),
    )

    if not isinstance(start_date, date):
        st.error("Please select a start date.")
        return

    if not isinstance(end_date, date):
        st.error("Please select an end date.")
        return

    if start_date > end_date:
        st.error("Start date cannot be after end date.")
        return

    params: dict[str, str] = {
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
    }

    try:
        summary: dict[str, Any] = fetch_data(
            "/sales/summary", params
        )

        monthly: list[dict[str, Any]] = fetch_data(
            "/sales/monthly", params
        )

    except requests.RequestException:
        st.error(
            "Unable to retrieve sales data. "
            "Please check the FastAPI server."
        )
        return

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Revenue",
        f"${summary['total_revenue']:,.2f}",
    )

    col2.metric(
        "Total Orders",
        f"{summary['total_orders']:,}",
    )

    col3.metric(
        "Average Order Value",
        f"${summary['average_order_value']:,.2f}",
    )

    st.subheader("Monthly Revenue Trend")

    if not monthly:
        st.info("No sales data for this date range.")
        return

    df: pd.DataFrame = pd.DataFrame(monthly)

    st.line_chart(
        df,
        x="month",
        y="revenue",
    )

    st.subheader("Monthly Revenue Data")

    st.dataframe(df)


if __name__ == "__main__":
    main()
