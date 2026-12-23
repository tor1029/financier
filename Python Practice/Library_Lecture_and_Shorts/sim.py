#this pertains to the library lecture as an independent assignment pertaining somewhat to finance
import sys
import statistics as stat
import random
from tabulate import tabulate
import yfinance as yf

def main():
    if len(sys.argv) < 4:
        sys.exit("Please follow the format: <file> <TICKER> <DAYS> <# SIMULATIONS>.\n")
    else:
        price_data, ticker, days, simulations = fetch_prices()
        recent_close, pct_change, mean_returns, dev_returns = daily_returns(price_data, ticker)
        results_container = simulate_terminal_prices(recent_close, mean_returns, dev_returns, days, simulations)
        summarize(results_container)

def fetch_prices():
    try:
        days = int(sys.argv[2])
        simulations = int(sys.argv[3])
    except ValueError:
        print("Error: Please input days and # of simulations as a whole number")
        sys.exit()
    if days < 1 or simulations < 1:
        raise ValueError("Please input days/simulations as greater than 1.")
    else:
        ticker = (sys.argv[1].upper())
        period_back = str(int(input("Please input how many days you would like to have for the historical prices (ie 30, 90, 252).\n"))) + 'd'
        price_data = yf.download(ticker, period=period_back)
        return price_data, ticker, days, simulations

def daily_returns(price_data, ticker):
    pct_change = price_data["Close"][ticker].dropna()
    recent_close = float(pct_change.iloc[-1])
    pct_change = price_data["Close"][ticker].pct_change().dropna()
    mean_returns = stat.mean(pct_change)
    dev_returns = stat.stdev(pct_change)
    return recent_close, pct_change, mean_returns, dev_returns

def simulate_terminal_prices(recent_close, mean_returns, dev_returns, days, simulations):
    results_container = []
    price = recent_close
    sim_place = 0
    while len(results_container) < simulations:
        while sim_place < int(days):
            monte = random.gauss(mean_returns, dev_returns)
            price = price * (1 + monte)
            sim_place += 1
        results_container.append(float(price))
        sim_place = 0
        price = recent_close
    return results_container

def summarize(results_container):
    data = [
       ["Mean Return", stat.mean(results_container)],
       ["Median Return", stat.median(results_container)],
       ["Highest Return", max(results_container)],
       ["Lowest Return", min(results_container)]
   ]
    headers = ["Metric, Prices on the Last Day", "Value"]
    print(tabulate(data, headers=headers, tablefmt="grid"))

if __name__ == "__main__":
    main()