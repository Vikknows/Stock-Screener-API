import yfinance as yf
import heapq

def get_top_k_stocks(score_map, k):
    heap = []
    
