import yfinance as yf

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