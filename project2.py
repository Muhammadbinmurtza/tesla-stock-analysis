import pandas as pd
import matplotlib.pyplot as plt
import mplfinance as mpf

# ------------------------------
# 1. Data Loading & Cleaning
# ------------------------------
def load_and_clean_data(file_path):
    df = pd.read_csv(file_path)
    df['Date'] = pd.to_datetime(df['Date'])
    df.fillna(0, inplace=True)
    df.drop_duplicates(inplace=True)
    df.sort_values(by='Date', inplace=True)
    df.set_index('Date', inplace=True)
    return df

# ------------------------------
# 2. Feature Engineering
# ------------------------------
def add_features(df):
    df['daily_close_return'] = df['Close'].pct_change() * 100
    df['daily_volume_change'] = df['Volume'].pct_change() * 100
    df['intraday_return'] = ((df['Close'] - df['Open']) / df['Open']) * 100
    df['MA20'] = df['Close'].rolling(20).mean()
    df['MA50'] = df['Close'].rolling(50).mean()
    df['MA200'] = df['Close'].rolling(200).mean()
    df['volatility_20'] = df['daily_close_return'].rolling(20).std()
    return df

# ------------------------------
# 3. Plot Functions
# ------------------------------
def plot_close_price(df, days=20):
    plt.figure(figsize=(20,10))
    plt.plot(df.index[:days], df['Close'][:days], label='Closing Price')
    plt.xlabel('Date')
    plt.ylabel('Close Price ($)')
    plt.title(f'Tesla Closing Prices (First {days} Days)')
    plt.legend()
    plt.grid(True)
    plt.savefig('tesla_closing_price_10_days.png', dpi=300, bbox_inches='tight')
    plt.show()

def plot_year_end_close(df):
    
    # Resample to get year-end closing prices
    year_end_close = df['Close'].resample('A').last()
    
    # Define the range of years to display
    all_years = list(range(2010, 2023))
    
    # Convert DatetimeIndex to integer years
    year_end_close.index = year_end_close.index.year
    
    # Reindex to include all years in the range
    year_end_close = year_end_close.reindex(all_years)
    
    # Extract x and y for plotting
    x = year_end_close.index
    y = year_end_close.values
    
    # Plotting
    plt.figure(figsize=(20,10))
    plt.bar(x, y, color='orange', label='Year End Closing Price')
    plt.xlabel('Years')
    plt.ylabel('Closing Price ($)')
    plt.title('Tesla Closing Prices from 2010 to 2022')
    plt.legend()
    plt.grid(True, linestyle='--', linewidth=0.5)
    plt.savefig('tesla_year_end_closing_price.png', dpi=300, bbox_inches='tight')
    plt.show()
    
def plot_candlestick(df):
    mpf.plot(
        df[['Open','High','Low','Close','Volume']],
        type='candle',
        volume=True,
        style='yahoo',
        figratio=(16,9),
        figscale=1.5,
        title='Tesla Stock Price Candlestick Chart',
        savefig='tesla_candlestick_chart.png'
    )

def plot_yearly_volume(df):
    yearly_volume = df['Volume'].resample('A').sum()
    plt.figure(figsize=(20,8))
    plt.bar(yearly_volume.index.year, yearly_volume.values, color='purple', label='Yearly Volume')
    plt.xlabel('Year')
    plt.ylabel('Volume')
    plt.title('Tesla Yearly Trading Volume')
    plt.legend()
    plt.grid(True, linestyle='--', linewidth=0.5)
    plt.savefig('tesla_yearly_trading_volume.png', dpi=300, bbox_inches='tight')
    plt.show()

def plot_price_spikes_drops(df, top_n=5):
    top_spikes = df['daily_close_return'].nlargest(top_n)
    top_drops = df['daily_close_return'].nsmallest(top_n)
    
    plt.figure(figsize=(20,8))
    plt.plot(df.index, df['Close'], label='Close Price')
    plt.scatter(top_spikes.index, df.loc[top_spikes.index, 'Close'], color='green', marker='^', s=150, label='Spikes')
    plt.scatter(top_drops.index, df.loc[top_drops.index, 'Close'], color='red', marker='v', s=150, label='Drops')
    plt.xlabel('Date')
    plt.ylabel('Close Price ($)')
    plt.title('Major Price Spikes and Drops')
    plt.legend()
    plt.grid(True)
    plt.savefig('tesla_major_price_spikes_and_drops.png', dpi=300, bbox_inches='tight')
    plt.show()

def plot_price_vs_volume(df):
    fig, ax1 = plt.subplots(figsize=(20,8))
    ax1.plot(df.index, df['Close'], color='blue', label='Close Price')
    ax1.set_ylabel('Close Price ($)', color='blue')
    ax1.tick_params(axis='y', labelcolor='blue')
    
    ax2 = ax1.twinx()
    ax2.bar(df.index, df['Volume'], color='gray', alpha=0.3, label='Volume')
    ax2.set_ylabel('Volume', color='gray')
    ax2.tick_params(axis='y', labelcolor='gray')
    
    plt.title('Tesla Price vs Trading Volume')
    fig.tight_layout()
    plt.savefig('tesla_price_vs_trading_volume.png', dpi=300, bbox_inches='tight')
    plt.show()

def plot_moving_averages(df):
    plt.figure(figsize=(20,8))
    plt.plot(df.index, df['Close'], label='Close Price')
    plt.plot(df.index, df['MA50'], label='50-Day MA', color='orange')
    plt.plot(df.index, df['MA200'], label='200-Day MA', color='green')
    plt.title('Tesla Price Trend with Moving Averages')
    plt.xlabel('Date')
    plt.ylabel('Close Price ($)')
    plt.legend()
    plt.grid(True)
    plt.savefig('tesla_price_trend_moving_averages.png', dpi=300, bbox_inches='tight')
    plt.show()

# ------------------------------
# 4. Main Execution
# ------------------------------
if __name__ == "__main__":
    file_path = 'TSLA.csv'
    df = load_and_clean_data(file_path)
    df = add_features(df)
    
    # Quick inspection
    print(df.head())
    print(df.info())
    print(df.describe())
    
    # Plots
    plot_close_price(df)
    plot_year_end_close(df)
    plot_candlestick(df)
    plot_yearly_volume(df)
    plot_price_spikes_drops(df)
    plot_price_vs_volume(df)
    plot_moving_averages(df)
