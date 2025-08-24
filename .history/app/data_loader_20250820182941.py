import yfinance as yf

def fetch_prices(ticker):
    data = yf.download(ticker, period="30d", auto_adjust=True)
    print(data.head)
    return data["Close"][ticker].tolist()
