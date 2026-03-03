from rest_framework import serializers

from .models import Trade


class TradeCreateUpdateSerializer(serializers.Serializer):
    market_type = serializers.ChoiceField(choices=Trade.MARKET_CHOICES)
    pair = serializers.CharField(max_length=32)
    direction = serializers.ChoiceField(choices=Trade.DIRECTION_CHOICES)
    entry_price = serializers.DecimalField(max_digits=20, decimal_places=8)
    stop_loss = serializers.DecimalField(max_digits=20, decimal_places=8)
    take_profit = serializers.DecimalField(max_digits=20, decimal_places=8)
    position_size = serializers.DecimalField(max_digits=20, decimal_places=8)
    risk_percent = serializers.DecimalField(max_digits=8, decimal_places=4)
    outcome = serializers.ChoiceField(choices=Trade.OUTCOME_CHOICES)
    session = serializers.CharField(max_length=100, required=False, allow_blank=True)
    strategy_tag = serializers.CharField(max_length=100, required=False, allow_blank=True)
    emotion_before = serializers.CharField(max_length=100, required=False, allow_blank=True)
    emotion_after = serializers.CharField(max_length=100, required=False, allow_blank=True)
    rule_followed = serializers.BooleanField()
    screenshot = serializers.ImageField(required=False, allow_null=True)
    notes = serializers.CharField(required=False, allow_blank=True)
    trade_date = serializers.DateField()

    def validate(self, attrs):
        instance = getattr(self, "instance", None)
        entry = attrs.get("entry_price", getattr(instance, "entry_price", None))
        stop_loss = attrs.get("stop_loss", getattr(instance, "stop_loss", None))
        take_profit = attrs.get("take_profit", getattr(instance, "take_profit", None))
        direction = attrs.get("direction", getattr(instance, "direction", None))
        if any(v is None for v in (entry, stop_loss, take_profit, direction)):
            return attrs
        if direction == Trade.BUY:
            if stop_loss >= entry:
                raise serializers.ValidationError("For buy trades, stop_loss must be below entry_price.")
            if take_profit <= entry:
                raise serializers.ValidationError("For buy trades, take_profit must be above entry_price.")
        else:
            if stop_loss <= entry:
                raise serializers.ValidationError("For sell trades, stop_loss must be above entry_price.")
            if take_profit >= entry:
                raise serializers.ValidationError("For sell trades, take_profit must be below entry_price.")
        return attrs


class TradeReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trade
        fields = (
            "id",
            "market_type",
            "pair",
            "direction",
            "entry_price",
            "stop_loss",
            "take_profit",
            "position_size",
            "risk_percent",
            "rr",
            "pnl",
            "outcome",
            "session",
            "strategy_tag",
            "emotion_before",
            "emotion_after",
            "rule_followed",
            "screenshot",
            "notes",
            "trade_date",
            "created_at",
        )
        read_only_fields = fields
