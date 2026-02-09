Tagline:
Interactive dashboard analyzing Crypto, Oil, and Stock Markets with SQL-powered insights.

Overview:
This project analyzes cryptocurrency market data using python, SQL and streamlit.
It focusses on Exploratoray Data Analysis(EDA) using pandas and Structured SQL quering, prsented through an interactive streamlit dashboard with sidebar option menu navigation.

Project Type: Analysis / Dashboard / SQL-Powered Analytics
Domain:       Cryptocurrency, Oil, and Stock Markets

Data analytics workflow overview:
https://chatgpt.com/s/m_6989c2bcec4481919e36e60ff64e1ee0

Technical Stack:
Frontend: Streamlit, Streamlit Option Menu
Backend / Database: MySQL (PyMySQL + SQLAlchemy)
Data Handling: pandas
Data Sources:
Cryptocurrency: Bitcoin, Ethereum, Tether
Oil: WTI daily prices
Stock Indices: ^GSPC, ^IXIC, ^NSEI (via yfinance)
Version control & hosting - GitHub

Key features:
Exploratory Data Analysis(EDA) using pandas.
SQL- based analysis on crptocurrency database.
Data filtering, cleaning, grouping, and aggregation.
Correlation analysis using MYSQL.
Interactive Streamlit dashboard with Sidebar option menu navigation.

How to run:
pip install -r requirements.txt
streamlit run cross_market.py

Data Processing & Analysis:
ELT Process: Extract from CSVs/APIs, transform with pandas (cleaning, filtering, feature engineering), load into MySQL.
Feature Engineering: Percentage price change, volatility per year, average daily prices.
EDA Findings:
Bitcoin moderately correlates with S&P 500; weak correlation with oil.
Top cryptocurrencies often move together.
Oil volatility influences market trends.
Statistical Techniques: Pearson correlation to measure linear relationships.

Business Insights & Recommendations:
Optimize portfolio allocation using cross-market insights.
Hedge risks and time investments during volatile periods.
Predict market movements by analyzing crypto and oil trends.

Learning outcomes:
Performing real-world EDA with pandas.
Writing effcient SQL queries.
Integrating SQL data with python
Building interactive dashboards using Streamlit
Organizing and documentting a capstone project on GitHub.

Author:
Saraswathy
Capstone-Project - Data Analytics



https://chatgpt.com/s/m_6989c2bcec4481919e36e60ff64e1ee0

