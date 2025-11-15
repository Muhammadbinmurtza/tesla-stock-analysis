# Tesla Stock Data Analysis

This repository contains a Python project for **analyzing Tesla (TSLA) stock data** using Pandas, Matplotlib, and mplfinance. The project performs data cleaning, feature engineering, and visualization to gain insights into Tesla's stock price movements, trading volume, and trends over time.

---

## Features

1. **Data Loading & Cleaning**
   - Reads CSV data and converts the `Date` column to datetime.
   - Fills missing values, removes duplicates, and sorts data by date.
   - Sets `Date` as the DataFrame index.

2. **Feature Engineering**
   - Calculates **daily returns** and **intraday returns**.
   - Computes **daily volume change**.
   - Calculates **moving averages** (20-day, 50-day, 200-day) for trend analysis.
   - Computes **20-day rolling volatility**.

3. **Visualizations**
   - **Short-term closing price**: Line plot for the first N days.
   - **Year-end closing prices**: Bar chart from 2010 to 2022.
   - **Candlestick chart**: OHLC price with trading volume.
   - **Yearly trading volume**: Bar chart showing yearly aggregated volume.
   - **Major price spikes and drops**: Highlights top 5 largest gains and losses.
   - **Price vs. volume**: Close price with corresponding trading volume on a dual-axis chart.
   - **Moving averages trend**: Close price with 50-day and 200-day moving averages.

4. **Save Plots**
   - All plots are saved as high-resolution PNG files for reporting or presentation.

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/tesla-stock-analysis.git
cd tesla-stock-analysis

pip install pandas matplotlib mplfinance

python tesla_analysis.py

tesla-stock-analysis/
│
├─ TSLA.csv                 # Tesla stock data
├─ tesla_analysis.py        # Main Python script
├─ tesla_closing_price_10_days.png
├─ tesla_year_end_closing_price.png
├─ tesla_candlestick_chart.png
├─ tesla_yearly_trading_volume.png
├─ tesla_major_price_spikes_and_drops.png
├─ tesla_price_vs_trading_volume.png
├─ tesla_price_trend_moving_averages.png
└─ README.md
