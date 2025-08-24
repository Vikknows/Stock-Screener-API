import yfinance as yf

def fetch_prices(ticker):
    data = yf.download(ticker, period="30d")
    return data["Close"].tolist()

def calculate_percent_return(prices):
    percent_return = ((prices[-1] - prices[0])/prices[0]) * 100
    return percent_return