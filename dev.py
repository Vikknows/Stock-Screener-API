from app.data_loader import fetch_prices
from app.metrics import calculate_percent_return
from app.heap_utils import rank_stocks_by_percent_return
from app.metrics import calculate_volatility
from app.metrics import calculate_sharpe_ratio
from app.metrics import calculate_max_drawdown
from app.metrics import calculate_sma_deviation

score_map = {}
k = 5

top_k_stocks = rank_stocks_by_percent_return(score_map, k)

print("Top-k stocks by percent return:")
for score, ticker in top_k_stocks:
    print(f"{ticker}: {score:.2f}%")

ticker = "AAPL"
prices = fetch_prices(ticker)

vol_of_Apple = calculate_volatility(prices)
print(f"Volatility of {ticker}: {vol_of_Apple:.4f}")

sharpe_of_Apple = calculate_sharpe_ratio(prices)
print(f"Sharpe Ratio of {ticker}: {sharpe_of_Apple:.4f}")

print(f"Max drawdown of {ticker}: {calculate_max_drawdown(prices):.4f}")

print(f"SMA Deviation of {ticker}: {calculate_sma_deviation(prices):.4f}")