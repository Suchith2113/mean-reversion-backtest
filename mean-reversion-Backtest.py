import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --------------------------
# Parameters
# --------------------------
ticker = "HDFCBANK.NS"   # Example: INFY.NS, TCS.NS, HDFCBANK.NS
start = "2023-01-01"
end   = "2024-12-31"

lookback = 50
entry_z  = 1.5
exit_z   = 0.5
initial_capital = 100000

# --------------------------
# Download Data
# --------------------------
df = yf.download(ticker, start=start, end=end)

# force 'price' to be a Series, not DataFrame
if isinstance(df['Close'], pd.DataFrame):
    df['price'] = df['Close'].iloc[:, 0]
else:
    df['price'] = df['Close']

df = df[['price']].copy()

# --------------------------
# Rolling stats & z-score
# --------------------------
df['mean'] = df['price'].rolling(lookback).mean()
df['std']  = df['price'].rolling(lookback).std()
df['z']    = (df['price'] - df['mean']) / df['std']

# --------------------------
# Generate signals
# --------------------------
df['position'] = 0
pos = 0

for i in range(len(df)):
    if pd.isna(df['z'].iloc[i]):
        
        continue
    z = df['z'].iloc[i]

    # Entry
    if pos == 0:
        if z > entry_z:
            pos = -1   # short entry
        elif z < -entry_z:
            pos = 1    # long entry
    # Exit
    elif abs(z) < exit_z:
        pos = 0

    df.loc[df.index[i], 'position'] = pos

# Mark trade points
entries_long  = df[(df['position'] == 1) & (df['position'].shift(1) != 1)]
entries_short = df[(df['position'] == -1) & (df['position'].shift(1) != -1)]
exits         = df[(df['position'] == 0) & (df['position'].shift(1) != 0)]

# --------------------------
# Backtest equity curve
# --------------------------
df['market_ret'] = df['price'].pct_change()
df['strategy_ret'] = df['position'].shift(1) * df['market_ret']
df['equity'] = initial_capital * (1 + df['strategy_ret'].fillna(0)).cumprod()

# --------------------------
# Performance Metrics
# --------------------------
def CAGR(equity_series):
    start_val = equity_series.iloc[0]
    end_val = equity_series.iloc[-1]
    n_years = (equity_series.index[-1] - equity_series.index[0]).days / 365.25
    return (end_val/start_val)**(1/n_years) - 1

def sharpe_ratio(returns, rf=0.0):
    excess_ret = returns - rf/252
    return np.sqrt(252) * excess_ret.mean() / excess_ret.std()

def max_drawdown(equity_series):
    roll_max = equity_series.cummax()
    drawdown = equity_series/roll_max - 1
    return drawdown.min()


cagr = CAGR(df['equity'])
sharpe = sharpe_ratio(df['strategy_ret'].dropna())
mdd = max_drawdown(df['equity'])

print("Performance Metrics")
print(f"CAGR: {cagr:.2%}")
print(f"Sharpe Ratio: {sharpe:.2f}")
print(f"Max Drawdown: {mdd:.2%}")

# --------------------------
# Plot results
# --------------------------
plt.figure(figsize=(14,6))
plt.plot(df.index, df['price'], label='Price', color='black')
plt.plot(df.index, df['mean'], label=f'Rolling mean ({lookback}d)', color='blue')
plt.scatter(entries_long.index, entries_long['price'], marker='^', color='green', s=100, label='Long Entry')
plt.scatter(entries_short.index, entries_short['price'], marker='v', color='red', s=100, label='Short Entry')
plt.scatter(exits.index, exits['price'], marker='o', color='orange', s=80, label='Exit')
plt.title(f"Mean Reversion Signals - {ticker}")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.show()

plt.figure(figsize=(14,4))
plt.plot(df.index, df['equity'], label='Strategy Equity', color='purple')
plt.title("Strategy Equity Curve")
plt.xlabel("Date")
plt.ylabel("Portfolio Value")
plt.legend()
plt.show()