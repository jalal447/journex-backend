from decimal import Decimal, ROUND_HALF_UP

from django.db.models import QuerySet
from rest_framework.exceptions import ValidationError

from apps.subscriptions.services import can_user_create_trade

from .models import Trade


Q4 = Decimal("0.0001")
Q8 = Decimal("0.00000001")


def _calculate_rr(entry_price: Decimal, stop_loss: Decimal, take_profit: Decimal) -> Decimal:
    risk = abs(entry_price - stop_loss)
    reward = abs(take_profit - entry_price)
    if risk == 0:
        return Decimal("0")
    return (reward / risk).quantize(Q4, rounding=ROUND_HALF_UP)


def _calculate_pnl(
    *,
    outcome: str,
    entry_price: Decimal,
    stop_loss: Decimal,
    take_profit: Decimal,
    position_size: Decimal,
) -> Decimal:
    risk_per_unit = abs(entry_price - stop_loss)
    reward_per_unit = abs(take_profit - entry_price)
    risk_amount = risk_per_unit * position_size
    reward_amount = reward_per_unit * position_size
    if outcome == Trade.WIN:
        return reward_amount.quantize(Q8, rounding=ROUND_HALF_UP)
    if outcome == Trade.LOSS:
        return (-risk_amount).quantize(Q8, rounding=ROUND_HALF_UP)
    return Decimal("0").quantize(Q8, rounding=ROUND_HALF_UP)


def list_user_trades(*, user) -> QuerySet[Trade]:
    return Trade.objects.filter(user=user)


def create_trade(*, user, data: dict) -> Trade:
    if not can_user_create_trade(user):
        raise ValidationError("Free tier trade limit reached. Upgrade to Pro for unlimited trades.")
    rr = _calculate_rr(data["entry_price"], data["stop_loss"], data["take_profit"])
    pnl = _calculate_pnl(
        outcome=data["outcome"],
        entry_price=data["entry_price"],
        stop_loss=data["stop_loss"],
        take_profit=data["take_profit"],
        position_size=data["position_size"],
    )
    return Trade.objects.create(user=user, rr=rr, pnl=pnl, **data)


def update_trade(*, trade: Trade, data: dict) -> Trade:
    for field, value in data.items():
        setattr(trade, field, value)
    trade.rr = _calculate_rr(trade.entry_price, trade.stop_loss, trade.take_profit)
    trade.pnl = _calculate_pnl(
        outcome=trade.outcome,
        entry_price=trade.entry_price,
        stop_loss=trade.stop_loss,
        take_profit=trade.take_profit,
        position_size=trade.position_size,
    )
    trade.save()
    return trade

