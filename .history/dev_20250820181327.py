from app.data_loader import fetch_prices
from app.metrics import calculate_percent_return

ticker = "AAPL"
prices = fetch_prices(ticker)
percent = calculate_percent_return(prices)

print(f"{ticker} percent return over last 30 days: {percent:.2f}%")