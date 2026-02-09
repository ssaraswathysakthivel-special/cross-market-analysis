import streamlit as st
from datetime import date
import pymysql
conn = pymysql.connect(host="localhost", user="root", password="sara", database="Cross_Market")
import streamlit_option_menu
from streamlit_option_menu import option_menu
import pandas as pd

st.set_page_config (page_title="Cross Market Analytics", layout="wide")


st.markdown(
    """
    <div style="
        background: linear-gradient(90deg, #ff6b6b, #4ecdc4);
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        margin-bottom: 10px;
    ">
        <h1 style="color:#111; font-size:2.5rem; margin:0;">
            📊 Cross Market Analytics
        </h1>
        
    </div>
    """,
    unsafe_allow_html=True
)

st.caption(":blue[Crypto + Oil + Stock Market | SQL-Powered Analytics]")


queries = {
    "1) Find the top 3 cryptocurrencies by market cap": """
        SELECT date, price_usd
        FROM top3_coins_prices
        WHERE coin_id = 'bitcoin'
        ORDER BY price_usd DESC
        LIMIT 3;
    """,
    "2) List all coins where circulating supply exceeds 90% of total supply": """
     SELECT id, name, circulating_supply, total_supply
     FROM coins_metadata
     WHERE total_supply IS NOT NULL
     AND circulating_supply / total_supply > 0.9;
   """,
    "G3) Get coins that are within 10% of their all-time-high (ATH)": """
     SELECT id, name, current_price,ath
     from coins_metadata
     WHERE ath IS NOT NULL
     AND current_price >= ath * 0.9;
   """,
    "4) Find the average market cap rank of coins with volume above $1B": """
     SELECT AVG(market_cap_rank) AS avg_market_cap_rank
     FROM coins_metadata
     WHERE total_volume > 1000000000;
   """,
    "5) Get the most recently updated coin": """
     SELECT id, name, last_updated
     from coins_metadata
     ORDER BY last_updated DESC 
     limit 1;
     """,
    "6) Find the highest daily price of Bitcoin in the last 365 days": """
     SELECT MAX(price_usd) AS highest_price
     from top3_coins_prices
     WHERE coin_id = 'bitcoin'
     AND date >= DATE_SUB(CURDATE(), INTERVAL 365 DAY);
     """,
     "7) Calculate the average daily price of Ethereum in the past 1 year": """
      SELECT AVG(price_usd) AS avg_price
      FROM top3_coins_prices
      WHERE coin_id = 'ethereum'
      AND date >= DATE_SUB(CURDATE(), INTERVAL 365 DAY);
    """,
    "8) Show the daily price trend of Bitcoin in March 2025": """
     SELECT coin_id,date,price_usd AS daily_price
     from top3_coins_prices
     WHERE coin_id = 'bitcoin'
     AND date BETWEEN '2025-03-01' AND '2025-03-31'
     ORDER BY date;
   """,
    "9) Find the coin with the highest average price over 1 year": """
    SELECT coin_id, AVG(price_usd) AS avg_price
    FROM top3_coins_prices
    WHERE date >= CURDATE() - INTERVAL 365 DAY
    GROUP BY coin_id
    ORDER BY avg_price DESC
    LIMIT 1;
   """,
    "10) Get the % change in Bitcoin’s price between March 2025 and Jan 2026": """
    SELECT
    (
        MAX(CASE WHEN date = '2026-01-31' THEN price_usd END)
        -
        MAX(CASE WHEN date = '2025-03-30' THEN price_usd END)
    )
    / MAX(CASE WHEN date = '2025-03-30' THEN price_usd END) * 100
    AS percent_change
   FROM top3_coins_prices
WHERE coin_id = 'bitcoin'
  AND date IN ('2025-03-30', '2026-01-31');
""",
    "11) Find the highest oil price in the last 5 years": """
SELECT  MAX(price) AS highest_price
from oil_prices
WHERE date >= DATE_SUB(CURDATE(), INTERVAL 5 YEAR);
""",
    "12) Get the average oil price per year": """
SELECT  AVG(price) AS avg_price
from oil_prices
WHERE date >= DATE_SUB(CURDATE(), INTERVAL 365 DAY);
""",
    "13) Show oil prices during COVID crash (March–April 2020)": """
SELECT  date, price AS oil_price
from oil_prices
WHERE date BETWEEN '2020-03-01' AND '2020-04-30';
""",
    "14) Find the lowest price of oil in the last 10 years":  """
SELECT MIN(price) AS lowest_price
from oil_prices
WHERE date >= DATE_SUB(CURDATE(), INTERVAL 10 YEAR);
""",
    "15) Calculate the volatility of oil prices (max-min difference per year)": """
    SELECT 
    YEAR(date) AS year,
    MAX(price) AS max_price,
    MIN(price) AS min_price,
    MAX(price) - MIN(price) AS volatility_price
FROM oil_prices
GROUP BY YEAR(date)
ORDER BY year;
""",
    "16) Get all stock prices for a given ticker": """
SELECT tickers, date, close
from stock_indices
WHERE tickers IN ("^GSPC", "^IXIC", "^NSEI")
ORDER BY date;
""",
    "17) Find the highest closing price for NASDAQ (^IXIC)": """
SELECT MAX(close) AS highest_closing_price
from stock_indices
WHERE tickers = "^IXIC";
""",
    "18) List top 5 days with highest price difference (high - low) for S&P 500 (^GSPC)": """
SELECT high,close, date,
high - low AS highest_price_diff
from stock_indices
WHERE tickers = "^GSPC"
ORDER BY highest_price_diff
LIMIT 5;
""",
    "19) Get monthly average closing price for each ticker": """
SELECT
    tickers,
    YEAR(date) AS year,
    MONTH(date) AS month,
    AVG(close) AS avg_close_price
FROM stock_indices
WHERE tickers IN ("^GSPC", "^IXIC", "^NSEI")
GROUP BY tickers, YEAR(date), MONTH(date)
ORDER BY tickers, YEAR(date), MONTH(date);
""",
    "20) Get average trading volume of NSEI in 2024": """
SELECT
    tickers,
    AVG(close) AS avg_close
FROM stock_indices
WHERE tickers = "^GSPC" AND date
""",
    "21) Compare Bitcoin vs Oil average price in 2025": """
SELECT
    AVG(t.price_usd) AS avg_bitcoin_price,
    AVG(o.price) AS avg_oil_price
FROM top3_coins_prices t
JOIN oil_prices o
    ON t.date = o.date
WHERE t.coin_id = 'bitcoin'
  AND YEAR(t.date) = 2025;
""",
    "22) Check if Bitcoin moves with S&P 500 (correlation idea)": """
SELECT
(
    COUNT(*) * SUM(t.price_usd * s.close)
    - SUM(t.price_usd) * SUM(s.close)
) /
SQRT(
    (COUNT(*) * SUM(t.price_usd * t.price_usd)
        - POW(SUM(t.price_usd), 2))
    *
    (COUNT(*) * SUM(s.close * s.close)
        - POW(SUM(s.close), 2))
) AS bitcoin_sp500_correlation
FROM top3_coins_prices t
JOIN stock_indices s
    ON t.date = s.date
WHERE t.coin_id = 'bitcoin'
  AND s.tickers = '^GSPC'
  AND YEAR(t.date) = 2025;
""",
    "23) Compare Ethereum and NASDAQ daily prices for 2025": """
SELECT
    t.date, t.coin_id,
    t.price_usd AS ethereum_price,
    s.close AS NASDAQ_price
FROM top3_coins_prices t
JOIN stock_indices s
    ON t.date = s.date
WHERE t.coin_id = 'ethereum'
   AND s.tickers = '^IXIC'
  AND YEAR(t.date) = 2025
ORDER BY t.date;
""",
    "24) Find days when oil price spiked and compare with Bitcoin price change": """
WITH oil_changes AS (
    SELECT
        date,
        price,
        (price - LAG(price) OVER (ORDER BY date)) / LAG(price) OVER (ORDER BY date) * 100
            AS oil_pct_change
    FROM oil_prices
),
btc_changes AS (
    SELECT
        date,
        price_usd,
        (price_usd - LAG(price_usd) OVER (ORDER BY date)) / LAG(price_usd) OVER (ORDER BY date) * 100
            AS btc_pct_change
    FROM top3_coins_prices
    WHERE coin_id = 'bitcoin'
)
SELECT
    o.date,
    o.oil_pct_change,
    b.btc_pct_change
FROM oil_changes o
JOIN btc_changes b
    ON o.date = b.date
WHERE o.oil_pct_change >= 5
ORDER BY o.date;
""",
    "25) Compare top 3 coins daily price trend vs Nifty (^NSEI)": """
SELECT
 t.coin_id, t.date, t.price_usd,
 s.close
from top3_coins_prices t 
JOIN stock_indices s 
ON t.date = s.date
WHERE s.tickers = "^NSEI"
ORDER BY t.date, t.coin_id;
""",
    "26) Compare stock prices (^GSPC) with crude oil prices on the same dates": """
SELECT s.date, s.close,
o.price
from stock_indices s 
JOIN oil_prices o
ON s.date = o.date
WHERE s.tickers = "^GSPC"
ORDER BY s.date;
""",
    "27) Correlate Bitcoin closing price with crude oil closing price (same date)": """
SELECT
(
    COUNT(*) * SUM(b.price_usd * o.price)
    - SUM(b.price_usd) * SUM(o.price)
) /
SQRT(
    (COUNT(*) * SUM(b.price_usd * b.price_usd)
        - POW(SUM(b.price_usd), 2))
    *
    (COUNT(*) * SUM(o.price * o.price)
        - POW(SUM(o.price), 2))
) AS btc_oil_correlation
FROM top3_coins_prices b
JOIN oil_prices o
    ON b.date = o.date
WHERE b.coin_id = 'bitcoin'
  AND YEAR(b.date) = 2025;
""",
    "28) Compare NASDAQ (^IXIC) with Ethereum price trends": """
SELECT s.date, s.close,
t.price_usd
from stock_indices s 
JOIN top3_coins_prices t
ON s.date = t.date
WHERE s.tickers = "^IXIC"
ORDER BY s.date;
""",
    "29) Join top 3 crypto coins with stock indices for 2025":  """
SELECT t.date, t.price_usd, t.coin_id,
s.close, s.tickers
from top3_coins_prices t 
JOIN stock_indices s
ON t.date = s.date
WHERE tickers IN ("^GSPC", "^IXIC", "^NSEI")
ORDER BY t.coin_id, t.date = 2025;
""",
    "30) Multi-join: stock prices, oil prices, and Bitcoin prices for daily comparison": """
SELECT
    t.date,
    t.price_usd AS bitcoin_price,
    s.close AS sp500_close,
    o.price AS oil_price
FROM top3_coins_prices t
JOIN stock_indices s
    ON t.date = s.date
JOIN oil_prices o
    ON t.date = o.date
WHERE t.coin_id = 'bitcoin'
  AND s.tickers = '^GSPC'
  AND YEAR(t.date) = 2025
ORDER BY t.date;
"""
}




def filters_and_exploration(conn):
    st.header("Filters & Data Exploration")

    # ---------- DATE FILTERS ----------
    col1, col2 = st.columns(2)

    with col1:
        start_date = st.date_input(
            "Start Date",
            value=date(2025, 1, 1)
        )

    with col2:
        end_date = st.date_input(
            "End Date",
            value=date(2025, 1, 31)
        )

    # ---------- AVERAGE METRICS QUERY ----------
    avg_query = f"""
        SELECT
            COALESCE(AVG(CASE WHEN t.coin_id = 'bitcoin' THEN t.price_usd END), 0) AS avg_bitcoin,
            COALESCE(AVG(o.price), 0) AS avg_oil,
            COALESCE(AVG(CASE WHEN s.tickers = '^GSPC' THEN s.close END), 0) AS avg_sp500,
            COALESCE(AVG(CASE WHEN s.tickers = '^NSEI' THEN s.close END), 0) AS avg_nifty
        FROM top3_coins_prices t
        JOIN oil_prices o ON t.date = o.date
        JOIN stock_indices s ON t.date = s.date
        WHERE t.date BETWEEN '{start_date}' AND '{end_date}';
    """

    avg_df = pd.read_sql(avg_query, conn)

    # ---------- METRICS ----------
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("₿ Bitcoin Avg", f"${avg_df['avg_bitcoin'][0]:,.2f}")
    col2.metric("🛢️ Oil Avg", f"${avg_df['avg_oil'][0]:,.2f}")
    col3.metric("📈 S&P 500 Avg", f"{avg_df['avg_sp500'][0]:,.2f}")
    col4.metric("🇮🇳 NIFTY Avg", f"{avg_df['avg_nifty'][0]:,.2f}")

    # ---------- DAILY SNAPSHOT TABLE ----------
    snapshot_query = f"""
        SELECT
            t.date,
            MAX(t.price_usd) AS bitcoin_price,
            MAX(o.price) AS oil_price,
            MAX(CASE WHEN s.tickers = '^GSPC' THEN s.close END) AS sp500_close,
            MAX(CASE WHEN s.tickers = '^NSEI' THEN s.close END) AS nifty_close
        FROM top3_coins_prices t
        JOIN oil_prices o ON t.date = o.date
        JOIN stock_indices s ON t.date = s.date
        WHERE t.date BETWEEN '{start_date}' AND '{end_date}'
        GROUP BY t.date
        ORDER BY t.date;
    """

    snapshot_df = pd.read_sql(snapshot_query, conn)

    st.subheader("📅 Daily Market Snapshot")
    st.dataframe(snapshot_df, use_container_width=True)

def sql_query_runner(conn):
    st.header("🔹 SQL Query Runner")
    st.caption(":blue[Run predefined SQL analytics queries directly inside Streamlit]")

    # ---------- QUERY SELECTION ----------
    selected_query_name = st.selectbox(
        "Select a SQL query:",
        list(queries.keys())
    )

    st.code(queries[selected_query_name], language="sql")

    # ---------- RUN BUTTON ----------
    if st.button("▶ Run Query"):
        try:
            result_df = pd.read_sql(
                queries[selected_query_name],
                conn
            )

            st.success("Query executed successfully ✅")
            st.dataframe(result_df, use_container_width=True)

        except Exception as e:
            st.error("Error executing query ❌")
            st.write(e)

    

def crypto_analysis(conn):
    st.header("🔹 Crypto Price")
    st.caption(":blue[Analyze daily price trends for top cryptocurrencies]")

    coin = st.selectbox(
        "Select Cryptocurrency:",
        ["bitcoin", "ethereum", "tether"]
    )

    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input(
            "Start Date",
            value=date(2025, 1, 1),
            key="crypto_start_date"
        )

    with col2:
        end_date = st.date_input(
            "End Date",
            value=date(2025, 1, 31),
            key="crypto_end_date"
        )

    query = f"""
        SELECT date, price_usd
        FROM top3_coins_prices
        WHERE coin_id = '{coin}'
          AND date BETWEEN '{start_date}' AND '{end_date}'
        ORDER BY date;
    """

    # ---------- FETCH DATA ----------
    df = pd.read_sql(query, conn)

    # ---------- VALIDATION ----------
    if df.empty:
        st.warning("No data available for the selected period.")
    else:
        st.subheader("📈 Daily Price Trend")
        st.line_chart(df.set_index("date")["price_usd"])

        st.subheader("📋 Daily Price Table")
        st.dataframe(df, use_container_width=True)


with st.sidebar:
    selected = option_menu(
        "Navigator",
        ["Filters & Data Exploration", "SQL Query Runner", "Crypto Analysis"],
        icons=["filter", "database", "graph-up"],
        default_index=0
    )
if selected == "Filters & Data Exploration":
    filters_and_exploration(conn)
elif selected == "SQL Query Runner":
       sql_query_runner(conn)    
elif selected == "Crypto Analysis":
        crypto_analysis(conn)



