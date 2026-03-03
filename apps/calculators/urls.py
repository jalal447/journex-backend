from django.urls import path

from .views import CryptoFuturesView, ForexPositionSizeView, RiskRewardView


urlpatterns = [
    path("forex-position-size/", ForexPositionSizeView.as_view(), name="forex-position-size"),
    path("crypto-futures/", CryptoFuturesView.as_view(), name="crypto-futures"),
    path("risk-reward/", RiskRewardView.as_view(), name="risk-reward"),
]

