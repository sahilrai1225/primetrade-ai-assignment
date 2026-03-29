# primetrade-ai-assignment

# 📊 Trading Behavior & Sentiment Analysis Dashboard

This project analyzes how **market sentiment (Fear/Greed)** influences trader behavior and performance using Hyperliquid trading data.

It combines **data analysis, machine learning, and an interactive Streamlit dashboard** to extract actionable trading insights.

---

## 🚀 Project Overview

- Analyze relationship between **market sentiment and trader performance**
- Identify **behavioral patterns** (position sizing, trade frequency, bias)
- Build a **predictive model** for next-day profitability
- Deploy insights via an **interactive Streamlit dashboard**

---

## 📁 Dataset

1. **Bitcoin Market Sentiment (Fear/Greed)**

- Columns: `Date`, `Classification`

1. **Hyperliquid Historical Trader Data**

- Fields: `account`, `symbol`, `price`, `size`, `side`, `time`, `closedPnL`, etc.

---

## ⚙️ Tech Stack

- Python
- Pandas, NumPy
- Matplotlib, Seaborn
- Scikit-learn
- Streamlit

---

## 🧠 Features

- Data cleaning and time alignment
- Feature engineering:
- Daily PnL
- Win rate
- Trade frequency
- Position size
- Long/Short ratio
- Behavioral segmentation
- Predictive ML model (Random Forest)
- Interactive dashboard

---

## 📦 Installation

Clone the repository:

<pre class="overflow-visible! px-0!" data-start="1407" data-end="1522"><div class="relative w-full mt-4 mb-1"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border border-token-border-light border-radius-3xl corner-superellipse/1.1 rounded-3xl"><div class="h-full w-full border-radius-3xl bg-token-bg-elevated-secondary corner-superellipse/1.1 overflow-clip rounded-3xl lxnfua_clipPathFallback"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="w-full overflow-x-hidden overflow-y-auto"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼk ͼy"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span class="ͼs">git</span><span> clone https://github.com/your-username/trading-sentiment-analysis.git</span><br/><span class="ͼs">cd</span><span> trading-sentiment-analysis</span></div></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

Create virtual environment (recommended):

<pre class="overflow-visible! px-0!" data-start="1567" data-end="1677"><div class="relative w-full mt-4 mb-1"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border border-token-border-light border-radius-3xl corner-superellipse/1.1 rounded-3xl"><div class="h-full w-full border-radius-3xl bg-token-bg-elevated-secondary corner-superellipse/1.1 overflow-clip rounded-3xl lxnfua_clipPathFallback"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="w-full overflow-x-hidden overflow-y-auto"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼk ͼy"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span>python </span><span class="ͼu">-m</span><span> venv .venv</span><br/><span class="ͼs">source</span><span> .venv/bin/activate   </span><span class="ͼl"># Mac/Linux</span><br/><span>.venv\Scripts\activate      </span><span class="ͼl"># Windows</span></div></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

Install dependencies:

<pre class="overflow-visible! px-0!" data-start="1702" data-end="1745"><div class="relative w-full mt-4 mb-1"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border border-token-border-light border-radius-3xl corner-superellipse/1.1 rounded-3xl"><div class="h-full w-full border-radius-3xl bg-token-bg-elevated-secondary corner-superellipse/1.1 overflow-clip rounded-3xl lxnfua_clipPathFallback"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="w-full overflow-x-hidden overflow-y-auto"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼk ͼy"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span>pip install </span><span class="ͼu">-r</span><span> requirements.txt</span></div></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

---

## ▶️ How to Run

### 1. Run Jupyter Notebook (Analysis)

<pre class="overflow-visible! px-0!" data-start="1810" data-end="1838"><div class="relative w-full mt-4 mb-1"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border border-token-border-light border-radius-3xl corner-superellipse/1.1 rounded-3xl"><div class="h-full w-full border-radius-3xl bg-token-bg-elevated-secondary corner-superellipse/1.1 overflow-clip rounded-3xl lxnfua_clipPathFallback"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="w-full overflow-x-hidden overflow-y-auto"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼk ͼy"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span>jupyter notebook</span></div></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

Open:

<pre class="overflow-visible! px-0!" data-start="1846" data-end="1865"><div class="relative w-full mt-4 mb-1"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border border-token-border-light border-radius-3xl corner-superellipse/1.1 rounded-3xl"><div class="h-full w-full border-radius-3xl bg-token-bg-elevated-secondary corner-superellipse/1.1 overflow-clip rounded-3xl lxnfua_clipPathFallback"><div class="pointer-events-none absolute end-1.5 top-1 z-2 md:end-2 md:top-1"></div><div class="w-full overflow-x-hidden overflow-y-auto pe-11 pt-3"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼk ͼy"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span>works.ipynb</span></div></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

---

### 2. Run Streamlit Dashboard

<pre class="overflow-visible! px-0!" data-start="1904" data-end="1937"><div class="relative w-full mt-4 mb-1"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border border-token-border-light border-radius-3xl corner-superellipse/1.1 rounded-3xl"><div class="h-full w-full border-radius-3xl bg-token-bg-elevated-secondary corner-superellipse/1.1 overflow-clip rounded-3xl lxnfua_clipPathFallback"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="w-full overflow-x-hidden overflow-y-auto"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼk ͼy"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span>streamlit run main.py</span></div></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

Then open in browser:

<pre class="overflow-visible! px-0!" data-start="1961" data-end="1990"><div class="relative w-full mt-4 mb-1"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border border-token-border-light border-radius-3xl corner-superellipse/1.1 rounded-3xl"><div class="h-full w-full border-radius-3xl bg-token-bg-elevated-secondary corner-superellipse/1.1 overflow-clip rounded-3xl lxnfua_clipPathFallback"><div class="pointer-events-none absolute end-1.5 top-1 z-2 md:end-2 md:top-1"></div><div class="w-full overflow-x-hidden overflow-y-auto pe-11 pt-3"><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼk ͼy"><div class="cm-scroller"><div class="cm-content q9tKkq_readonly"><span>http://localhost:8501</span></div></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

---

## 📊 Dashboard Features

- PnL distribution by sentiment
- Trade frequency & behavior analysis
- Position sizing insights
- Long/Short ratio visualization
- ML-based **next-day profitability prediction**

---

## 🔮 Machine Learning Model

- Model: Random Forest Classifier
- Objective: Predict **next-day profitability (binary)**
- Features:
- PnL
- Win rate
- Trade count
- Position size
- Long/Short ratio
- Sentiment

---

## 💡 Key Insights

- Fear regimes → high volatility, higher opportunity
- Greed regimes → overconfidence, lower edge
- Traders misallocate risk:
- Overexposed in Greed
- Underexposed in Fear

---

## 📈 Strategy Recommendations

- Reduce risk during **Greed** (crowded trades)
- Increase selective exposure during **Fear** (higher dispersion)
- Adapt strategy based on **trader behavior segments**

---

## 🛠️ Future Improvements

- Add XGBoost / LightGBM
- Walk-forward validation
- Sharpe ratio backtesting
- Real-time data integration
- Deploy on Streamlit Cloud

# 📊 Trading Behavior & Sentiment Analysis — Summary

## **Methodology**

We integrated two datasets: daily Bitcoin market sentiment (Fear/Greed) and high-frequency trader execution data from Hyperliquid.

The workflow followed three stages:

1. **Data Preparation**

- Converted timestamps to daily granularity and aligned both datasets on `Date`
- Aggregated trader-level daily metrics:
  - PnL (Closed PnL)
  - Win rate
  - Trade frequency
  - Average position size
  - Long/Short ratio
- Handled missing values and ensured no data leakage

1. **Exploratory & Behavioral Analysis**

- Compared trader performance across sentiment regimes (Fear, Neutral, Greed)
- Analyzed behavioral shifts in:
  - position sizing
  - trade frequency
  - directional bias
- Segmented traders into:
  - high vs low frequency
  - high vs low PnL
  - risk-based segments

1. **Predictive Modeling**

- Built a Random Forest model to predict **next-day profitability (binary)**
- Features: sentiment + behavioral metrics
- Used time-based train-test split to preserve temporal structure
- Generated probability-based trading signals

---

## **Key Insights**

1. **Volatility & Opportunity Concentrated in Fear Regimes**

   Fear periods show significantly wider PnL dispersion, indicating higher risk but also stronger alpha opportunities.

1. **Behavioral Bias: Overexposure in Greed, Underexposure in Fear**

   Traders increase position size during Greed (overconfidence) and reduce size during Fear (risk aversion), leading to suboptimal capital allocation.

1. **Trader Heterogeneity is Critical**

   Two distinct archetypes emerge:

- High-frequency, low-size traders (scalpers)
- Low-frequency, high-size traders (conviction-based)

  Performance varies significantly across these groups, making segmentation essential.

---

## **Strategy Recommendations**

1. **Contrarian Risk Allocation Strategy**

- Reduce position size and leverage during **Greed** (crowded, low-edge environment)
- Increase size selectively during **Fear** , where volatility creates higher return dispersion

1. **Behavior-Adaptive Trading Strategy**

- High-frequency traders should reduce activity in **Fear** to avoid noise-driven losses
- Low-frequency, high-conviction traders should concentrate trades in **Fear** and de-risk in **Greed**

---

## **Conclusion**

Market sentiment does not directly dictate directional bias but strongly influences **risk-taking behavior** .

The primary inefficiency lies in **how traders size and time their trades across regimes** , not in whether they go long or short.

This creates a clear opportunity for **sentiment-aware, behavior-adjusted trading strategies** that systematically exploit crowd biases.
