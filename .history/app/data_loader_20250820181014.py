import yfinance as yf

def fetch_prices(ticker):
    data = yf.download(ticker, period="30d")
    return data["Close"].tolist()
