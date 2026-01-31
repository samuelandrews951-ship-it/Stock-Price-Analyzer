import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Stock Price Analyzer", layout="centered")

st.title("📈 Stock Price Analyzer")

# File upload
uploaded_file = st.file_uploader("Upload Stock CSV File", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    # Convert Date column
    df['Date'] = pd.to_datetime(df['Date'])

    st.subheader("📊 Stock Data")
    st.dataframe(df)

    # Moving average input
    window = st.slider("Select Moving Average Window", 2, 30, 3)

    # Calculate moving average
    df['Moving Average'] = df['Close'].rolling(window=window).mean()

    # Trend analysis
    if df['Close'].iloc[-1] > df['Close'].iloc[0]:
        st.success("📈 Stock Trend: UP")
    else:
        st.error("📉 Stock Trend: DOWN")

    # Plot
    fig, ax = plt.subplots()
    ax.plot(df['Date'], df['Close'], label="Closing Price")
    ax.plot(df['Date'], df['Moving Average'], label="Moving Average")
    ax.set_xlabel("Date")
    ax.set_ylabel("Price")
    ax.set_title("Stock Price Analysis")
    ax.legend()

    st.pyplot(fig)

else:
    st.info("Please upload a CSV file to analyze stock prices.")
