# mean-reversion-backtest
Backtesting a mean reversion trading strategy on stocks using Python. Fetches data with yfinance, generates entry/exit signals with z-scores, and evaluates performance using CAGR, Sharpe ratio, and max drawdown with visualized equity curves.
Mean Reversion Strategy Backtest
Overview

This project implements a mean reversion trading strategy and backtests its performance on historical stock data.
Mean reversion strategies are based on the assumption that asset prices will tend to revert to their historical average over time.
The backtest evaluates how profitable the strategy would have been historically, including metrics such as returns, drawdowns, and Sharpe ratio.

Features:
Historical Data Loading: Load OHLC (Open, High, Low, Close) price data for stocks or ETFs.
Signal Generation: Create buy/sell signals based on deviations from the moving average (e.g., Bollinger Bands or Z-score).
Position Sizing: Allocate positions based on the generated signals.
Backtesting Engine: Simulates trading over historical data and calculates P&L.
Performance Metrics: Calculates cumulative returns, Sharpe ratio, maximum drawdown, and win/loss ratios.
Visualization: Plots stock prices, moving averages, buy/sell signals, and cumulative P&L.

Strategy Description
Calculate Moving Average (MA) of the stock price over a lookback period.
Compute Standard Deviation (STD) over the same period.

Generate Entry Signals:
Buy when price falls below MA - threshold * STD
Sell/Short when price rises above MA + threshold * STD

Exit Signals: Close positions when price returns to MA or crosses predefined exit criteria.
Position Sizing: Fixed-size or risk-adjusted based on account balance.
