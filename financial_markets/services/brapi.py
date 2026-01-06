import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://brapi.dev/api"
TOKEN = os.getenv("BRAPI_API_KEY")

def get_assets():
    url = f"{BASE_URL}/quote/list"
    params = {
        "token": TOKEN
    }

    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()
    print(json.dumps(data, indent=2)[:1000])

    return data

def asset_data(ticker: str, range: str = "1d", interval: str = "1m"):
    url = f"{BASE_URL}/quote/{ticker}"
    
    params = {
        "token": TOKEN,
        "range": range,
        "modules": "summaryProfile"
    }

    if interval:
        params["interval"] = interval

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    return data

if __name__ == "__main__":
    get_assets()