def forex_position_size(*, account_balance: float, risk_percent: float, entry_price: float, stop_loss_price: float) -> dict:
    risk_amount = account_balance * (risk_percent / 100.0)
    stop_distance = abs(entry_price - stop_loss_price)
    if stop_distance == 0:
        return {
            "risk_amount": round(risk_amount, 4),
            "stop_loss_distance": 0.0,
            "position_size_lots": 0.0,
        }
    # 1 standard lot ~= 100,000 units.
    lots = risk_amount / (stop_distance * 100000)
    return {
        "risk_amount": round(risk_amount, 4),
        "stop_loss_distance": round(stop_distance, 8),
        "position_size_lots": round(lots, 4),
    }


def crypto_futures_position(*, account_balance: float, risk_percent: float, entry_price: float, stop_loss_price: float) -> dict:
    risk_amount = account_balance * (risk_percent / 100.0)
    stop_distance = abs(entry_price - stop_loss_price)
    if stop_distance == 0:
        return {
            "risk_amount": round(risk_amount, 4),
            "stop_distance_percent": 0.0,
            "suggested_leverage": 1.0,
            "position_size": 0.0,
            "notional_value": 0.0,
        }

    stop_distance_pct = stop_distance / entry_price
    # Suggested leverage if full account balance is used as margin and max risk equals risk_amount.
    raw_leverage = (risk_percent / 100.0) / stop_distance_pct
    suggested_leverage = max(1.0, min(100.0, raw_leverage))

    position_size = risk_amount / stop_distance
    notional_value = position_size * entry_price
    return {
        "risk_amount": round(risk_amount, 4),
        "stop_distance_percent": round(stop_distance_pct * 100, 4),
        "suggested_leverage": round(suggested_leverage, 2),
        "position_size": round(position_size, 8),
        "notional_value": round(notional_value, 4),
    }


def risk_reward(*, entry_price: float, stop_loss: float, take_profit: float) -> dict:
    risk = abs(entry_price - stop_loss)
    reward = abs(take_profit - entry_price)
    rr = (reward / risk) if risk else 0.0
    return {
        "risk": round(risk, 8),
        "reward": round(reward, 8),
        "rr": round(rr, 4),
    }
