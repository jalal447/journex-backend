from django.contrib import admin

from .models import Trade


@admin.register(Trade)
class TradeAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "pair", "direction", "outcome", "trade_date", "pnl", "rr")
    list_filter = ("market_type", "direction", "outcome", "session", "trade_date")
    search_fields = ("pair", "strategy_tag", "notes")

