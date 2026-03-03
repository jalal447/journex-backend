from rest_framework import serializers


class ForexPositionSizeSerializer(serializers.Serializer):
    account_balance = serializers.FloatField(min_value=0.0)
    risk_percent = serializers.FloatField(min_value=0.0)
    entry_price = serializers.FloatField(min_value=0.00000001)
    stop_loss_price = serializers.FloatField(min_value=0.00000001)


class CryptoFuturesSerializer(serializers.Serializer):
    account_balance = serializers.FloatField(min_value=0.0)
    risk_percent = serializers.FloatField(min_value=0.0)
    entry_price = serializers.FloatField(min_value=0.00000001)
    stop_loss_price = serializers.FloatField(min_value=0.00000001)


class RiskRewardSerializer(serializers.Serializer):
    entry_price = serializers.FloatField(min_value=0.00000001)
    stop_loss = serializers.FloatField(min_value=0.00000001)
    take_profit = serializers.FloatField(min_value=0.00000001)
