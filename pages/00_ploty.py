import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta

st.set_page_config(
    page_title="Global Market Cap Top10 Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Global Market Cap TOP10 Stocks Dashboard")
st.markdown("최근 1년 주가 변화를 Yahoo Finance 데이터로 시각화")

# Global Market Cap Top 10
TOP10 = {
    "NVIDIA": "NVDA",
    "Apple": "AAPL",
    "Microsoft": "MSFT",
    "Amazon": "AMZN",
    "Alphabet": "GOOGL",
    "Meta": "META",
    "Broadcom": "AVGO",
    "TSMC": "TSM",
    "Tesla": "TSLA",
    "Saudi Aramco": "2222.SR"
}

@st.cache_data(ttl=3600)
def load_data():

    end = datetime.today()
    start = end - timedelta(days=365)

    df = yf.download(
        list(TOP10.values()),
        start=start,
        end=end,
        auto_adjust=True,
        progress=False
    )["Close"]

    return df

prices = load_data()

# 컬럼명을 회사명으로 변경
reverse_map = {v: k for k, v in TOP10.items()}
prices.columns = [reverse_map.get(col, col) for col in prices.columns]

# Normalize
normalized = prices.div(prices.iloc[0]).mul(100)

st.subheader("🚀 1년 수익률 비교 (기준값=100)")

fig = px.line(
    normalized,
    x=normalized.index,
    y=normalized.columns,
    labels={
        "value": "Normalized Price",
        "variable": "Company"
    }
)

fig.update_layout(
    height=700,
    hovermode="x unified",
    legend_title="Company"
)

st.plotly_chart(fig, use_container_width=True)

# Performance Table
performance = (
    (prices.iloc[-1] / prices.iloc[0] - 1)
    .sort_values(ascending=False)
    .mul(100)
    .round(2)
)

st.subheader("🏆 최근 1년 수익률")

perf_df = pd.DataFrame({
    "Company": performance.index,
    "Return (%)": performance.values
})

st.dataframe(
    perf_df,
    use_container_width=True,
    hide_index=True
)

# Individual Stock
selected = st.selectbox(
    "기업 선택",
    list(normalized.columns)
)

fig2 = px.area(
    prices,
    x=prices.index,
    y=selected,
    title=f"{selected} Price History"
)

fig2.update_layout(height=500)

st.plotly_chart(fig2, use_container_width=True)

st.caption(
    "Data Source: Yahoo Finance (yfinance)"
)
