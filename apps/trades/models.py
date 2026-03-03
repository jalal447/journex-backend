from decimal import Decimal

from django.conf import settings
from django.db import models


class Trade(models.Model):
    FOREX = "forex"
    CRYPTO = "crypto"
    MARKET_CHOICES = ((FOREX, "Forex"), (CRYPTO, "Crypto"))

    BUY = "buy"
    SELL = "sell"
    DIRECTION_CHOICES = ((BUY, "Buy"), (SELL, "Sell"))

    WIN = "win"
    LOSS = "loss"
    BREAKEVEN = "breakeven"
    OUTCOME_CHOICES = ((WIN, "Win"), (LOSS, "Loss"), (BREAKEVEN, "Breakeven"))

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="trades")
    market_type = models.CharField(max_length=20, choices=MARKET_CHOICES)
    pair = models.CharField(max_length=32)
    direction = models.CharField(max_length=10, choices=DIRECTION_CHOICES)
    entry_price = models.DecimalField(max_digits=20, decimal_places=8)
    stop_loss = models.DecimalField(max_digits=20, decimal_places=8)
    take_profit = models.DecimalField(max_digits=20, decimal_places=8)
    position_size = models.DecimalField(max_digits=20, decimal_places=8)
    risk_percent = models.DecimalField(max_digits=8, decimal_places=4)
    rr = models.DecimalField(max_digits=10, decimal_places=4, default=Decimal("0"))
    pnl = models.DecimalField(max_digits=20, decimal_places=8, default=Decimal("0"))
    outcome = models.CharField(max_length=20, choices=OUTCOME_CHOICES)
    session = models.CharField(max_length=100, blank=True)
    strategy_tag = models.CharField(max_length=100, blank=True)
    emotion_before = models.CharField(max_length=100, blank=True)
    emotion_after = models.CharField(max_length=100, blank=True)
    rule_followed = models.BooleanField(default=True)
    screenshot = models.ImageField(upload_to="trades/screenshots/", blank=True, null=True)
    notes = models.TextField(blank=True)
    trade_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-trade_date", "-created_at")

    def __str__(self) -> str:
        return f"{self.user_id} - {self.pair} - {self.trade_date}"

