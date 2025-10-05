import yfinance as yf

def calculate_percent_return(prices):
    percent_return = ((prices[-1] - prices[0])/prices[0]) * 100
    return percent_return

def calculate_volatility(prices):
    