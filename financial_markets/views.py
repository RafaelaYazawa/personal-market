from django.shortcuts import render
from .services.brapi import get_assets, asset_data
from datetime import datetime
# Create your views here.

def stock_list(request):
    data = get_assets()
    assets = data.get("stocks", [])
    print(data.keys())

    return render(request, "home.html", {
        "assets": assets
    })

def asset_detail(request, symbol):
    selected_range = request.GET.get("range") or "1d"
    selected_interval =  request.GET.get("interval") or "1d"

    data = asset_data(
        symbol, 
        range=selected_range,
        interval=selected_interval
    )

    print(data["results"])
    print(data.keys())
    summary = data.get("results", []) 
    info = summary[0] if summary else {}

    historicalPrice = info.get("historicalDataPrice", [])

    for candle in historicalPrice:
        candle["date_format"] = datetime.fromtimestamp(
            candle["date"]
        ).strftime("%d/%m/%y")

    return render(request, "data.html", {
        "infos": summary,
        "historical": historicalPrice, 
        "range": selected_range,
        "interval": selected_interval
    })