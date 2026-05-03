import requests

response = requests.get("https://api.exchangerate-api.com/v4/latest/USD")
data = response.json()

import json

eur_rate = data["rates"]["EUR"]
print(f"1 USD = {eur_rate} EUR")

