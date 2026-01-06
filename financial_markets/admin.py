from django.contrib import admin
from .models import Asset, DailyMarketData

# Register your models here.
admin.site.register(Asset)
admin.site.register(DailyMarketData)