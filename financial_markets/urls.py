from django.urls import path
from . import views

urlpatterns = [
    path("", views.stock_list, name="stock_list"),
    path("asset/<str:symbol>", views.asset_detail, name="asset_detail")
]