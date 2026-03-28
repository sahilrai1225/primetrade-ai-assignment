import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.ensemble import RandomForestClassifier

st.set_page_config(page_title="Trading Behavior Dashboard", layout="wide")

@st.cache_data
def load_data():
    sentiment = pd.read_csv("fear_greed_index.csv")
    trades = pd.read_csv("historical_data.csv")
    sentiment['classification'] = sentiment['classification'].replace({'Extreme Fear':'Fear', 'Extreme Greed': 'Greed'})

    sentiment['Date'] = pd.to_datetime(sentiment['date'])
    
    trades['Timestamp IST'] = pd.to_datetime(trades['Timestamp IST'], errors='coerce')
    trades['Date'] = pd.to_datetime(trades['Timestamp IST'].dt.date)

    return sentiment, trades

sentiment, trades = load_data()


trades['win'] = trades['Closed PnL'] > 0

daily_pnl = trades.groupby(['Account', 'Date'])['Closed PnL'].sum().reset_index()
win_rate = trades.groupby(['Account', 'Date'])['win'].mean().reset_index()
trade_count = trades.groupby(['Account', 'Date']).size().reset_index(name='num_trades')
avg_size = trades.groupby(['Account', 'Date'])['Size Tokens'].mean().reset_index()

ls = trades.groupby(['Account', 'Date', 'Side']).size().unstack(fill_value=0)
ls['long_short_ratio'] = ls.get('BUY', 0) / (ls.get('SELL', 1))
ls = ls.reset_index()[['Account', 'Date', 'long_short_ratio']]

# Merge
df = daily_pnl.merge(win_rate, on=['Account','Date'])
df = df.merge(trade_count, on=['Account','Date'])
df = df.merge(avg_size, on=['Account','Date'])
df = df.merge(ls, on=['Account','Date'])
df = df.merge(sentiment, on='Date', how='left')
df.dropna(axis=0,inplace=True)




st.sidebar.title("Filters")

selected_sentiment = st.sidebar.multiselect(
    "Select Sentiment",
    options=df['classification'].unique(),
    default=df['classification'].unique()
)

df = df[df['classification'].isin(selected_sentiment)]


st.title("📊 Trading Behavior & Sentiment Dashboard")



col1, col2, col3 = st.columns(3)

col1.metric("Avg PnL", round(df['Closed PnL'].mean(), 2))
col2.metric("Avg Win Rate", round(df['win'].mean(), 2))
col3.metric("Avg Trades/Day", round(df['num_trades'].mean(), 2))

st.subheader("PnL Distribution by Sentiment")

fig1, ax1 = plt.subplots()
sns.boxplot(data=df, x='classification', y='Closed PnL', ax=ax1)
st.pyplot(fig1)


st.subheader("Trade Frequency")

fig2, ax2 = plt.subplots()
sns.barplot(data=df, x='classification', y='num_trades', ax=ax2)
st.pyplot(fig2)


st.subheader("Average Position Size")

fig3, ax3 = plt.subplots()
sns.barplot(data=df, x='classification', y='Size Tokens', ax=ax3)
st.pyplot(fig3)
