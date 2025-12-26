import streamlit as st
import pandas as pd

# Page setup
st.set_page_config(page_title="Market Data Analysis Dashboard")

# Title
st.title("Financial Market Trend Analysis")
st.write("Research-style dashboard using Yahoo Finance CSV data")

# User input for Yahoo Finance CSV link
st.subheader("Enter Yahoo Finance CSV Download Link")

st.write(
    "Example:\n"
    "https://query1.finance.yahoo.com/v7/finance/download/^NSEI"
    "?period1=1577836800&period2=1704067200&interval=1d&events=history"
)

csv_url = st.text_input("Paste Yahoo Finance CSV URL here")

if csv_url:
    try:
        data = pd.read_csv(csv_url)

        st.subheader("Raw Data Preview")
        st.dataframe(data.tail())

        if "Date" in data.columns and "Close" in data.columns:
            data["Date"] = pd.to_datetime(data["Date"])
            data = data.set_index("Date")

            st.subheader("Closing Price Trend")
            st.line_chart(data["Close"])

            st.subheader("Analytical Observations")
            st.write("• Time-series movement reflects market trends")
            st.write("• Volatility indicates reaction to economic events")
            st.write("• Long-term trend helps identify growth or decline")

        else:
            st.error("CSV must contain 'Date' and 'Close' columns.")

    except Exception as e:
        st.error("Unable to load data. Please check the CSV link.")

# Footer
st.caption("Data Source: Yahoo Finance (CSV Download)")
