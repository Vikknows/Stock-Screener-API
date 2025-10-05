import yfinance as yf
import math

def calculate_percent_return(prices):
    percent_return = ((prices[-1] - prices[0])/prices[0]) * 100
    return percent_return

def calculate_volatility(prices):
    list1 = []
    for i in range(1, len(prices)):
        daily_return = (prices[i] - prices[i-1]) / prices[i-1]
        list1.append(daily_return)
    
    x = 0
    for i in list1:
        x += i

    y = 0
    for i in list1:
        y += i**2

    mean = x / len(list1)
    mean_of_squares = y / len(list1)
    variance = (mean_of_squares) - (mean)**2
    standard_deviation = (variance)**0.5

    return standard_deviation

def calculate_sharpe_ratio(prices):
    standard_deviation = calculate_volatility(prices)
    percent_return = calculate_percent_return(prices) / 100
    annual_rf = yf.Ticker("^IRX").history(period="1d")["Close"].iloc[0] / 100
    risk_free_rate = math.pow(1 + annual_rf, 30 / 252) - 1
    sharpe_ratio = (percent_return - risk_free_rate) / standard_deviation

    return sharpe_ratio

def calculate_max_drawdown(prices):
    days = 30
    peak_price = 0
    drawdown_list = []
    for i in range(days):
        if prices[i] > peak_price:
            peak_price = prices[i]
            drawdown = (peak_price - prices[i]) / peak_price

    
