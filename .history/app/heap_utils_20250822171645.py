import yfinance as yf
import heapq
from app.data_loader import fetch_prices
from app.metrics import calculate_percent_return

def rank_stocks_by_percent_return(score_map, k):
    heap = []
    tickers = [
    "AAPL",  # Apple
    "MSFT",  # Microsoft
    "GOOG",  # Alphabet (Google)
    "AMZN",  # Amazon
    "META",  # Meta (Facebook)
    "TSLA",  # Tesla
    "NVDA",  # Nvidia
    "BRK-B", # Berkshire Hathaway
    "JPM",   # JPMorgan Chase
    "UNH",   # UnitedHealth
    "V",     # Visa
    "MA",    # Mastercard
    "HD",    # Home Depot
    "PG",    # Procter & Gamble
    "XOM",   # Exxon Mobil
    "KO",    # Coca-Cola
    "PEP",   # PepsiCo
    "NFLX",  # Netflix
    "DIS",   # Disney
    "ORCL",  # Oracle
    "AVGO",  # Broadcom
    "ADBE",  # Adobe
    "INTC",  # Intel
    "CSCO",  # Cisco
    "CRM"    # Salesforce
    ]

    for ticker in tickers:
        prices = fetch_prices(ticker)
        score = calculate_percent_return(prices)
        score_map[ticker] = score
        heapq.heappush(heap, (score, ticker))
        if len(heap) > k:
            heapq.heappop(heap)

    top_k_stocks = sorted(heap, reverse=True)
    return top_k_stocks

    
