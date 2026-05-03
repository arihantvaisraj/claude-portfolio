import robin_stocks.robinhood as rh
import requests
import json
import os
from dotenv import load_dotenv

# Load credentials from .env file
load_dotenv()

email = os.getenv("ROBINHOOD_EMAIL")
password = os.getenv("ROBINHOOD_PASSWORD")

# Login
rh.login(
    email,
    password,
    store_session=True,
)

accounts = rh.account.load_account_profile()
# Pull holdings
holdings = rh.account.build_holdings()

print("=" * 60)
print("MY ROBINHOOD PORTFOLIO")
print("=" * 60)

for ticker, details in holdings.items():
    equity = float(details["equity"])
    pnl = float(details["percent_change"])
    allocation = float(details["percentage"])
    trend = "▲" if pnl > 0 else "▼"
    
    print(f"{ticker:<6} | {details['name']:<35} | ${equity:>8,.2f} | {allocation:>5.1f}% | {trend} {abs(pnl):.2f}%")