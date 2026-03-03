from decimal import Decimal

from django.db.models import Avg, Count, Q, Sum

from apps.trades.models import Trade


def _safe_decimal(value) -> Decimal:
    return value if value is not None else Decimal("0")


def _safe_float(value) -> float:
    if value is None:
        return 0.0
    return float(value)


def get_dashboard_summary(*, user) -> dict:
    trades = Trade.objects.filter(user=user)
    totals = trades.aggregate(
        total_trades=Count("id"),
        wins=Count("id", filter=Q(outcome=Trade.WIN)),
        losses=Count("id", filter=Q(outcome=Trade.LOSS)),
        breakeven=Count("id", filter=Q(outcome=Trade.BREAKEVEN)),
        avg_rr=Avg("rr"),
        total_pnl=Sum("pnl"),
    )
    total_trades = totals["total_trades"] or 0
    wins = totals["wins"] or 0
    win_rate = round((wins / total_trades) * 100, 2) if total_trades else 0.0
    return {
        "total_trades": total_trades,
        "wins": wins,
        "losses": totals["losses"] or 0,
        "breakeven": totals["breakeven"] or 0,
        "win_rate": win_rate,
        "avg_rr": _safe_float(totals["avg_rr"]),
        "total_pnl": _safe_float(totals["total_pnl"]),
    }


def get_win_rate(*, user) -> dict:
    summary = get_dashboard_summary(user=user)
    return {"win_rate": summary["win_rate"]}


def get_avg_rr(*, user) -> dict:
    value = Trade.objects.filter(user=user).aggregate(avg_rr=Avg("rr"))["avg_rr"]
    return {"avg_rr": _safe_float(value)}


def get_total_pnl(*, user) -> dict:
    value = Trade.objects.filter(user=user).aggregate(total_pnl=Sum("pnl"))["total_pnl"]
    return {"total_pnl": _safe_float(value)}


def get_equity_curve(*, user) -> list[dict]:
    daily = (
        Trade.objects.filter(user=user)
        .values("trade_date")
        .annotate(daily_pnl=Sum("pnl"))
        .order_by("trade_date")
    )
    running = Decimal("0")
    points = []
    for row in daily:
        running += _safe_decimal(row["daily_pnl"])
        points.append(
            {
                "date": row["trade_date"],
                "daily_pnl": _safe_float(row["daily_pnl"]),
                "equity": _safe_float(running),
            }
        )
    return points


def get_session_performance(*, user) -> list[dict]:
    rows = (
        Trade.objects.filter(user=user)
        .values("session")
        .annotate(
            total_trades=Count("id"),
            wins=Count("id", filter=Q(outcome=Trade.WIN)),
            total_pnl=Sum("pnl"),
            avg_rr=Avg("rr"),
        )
        .order_by("session")
    )
    result = []
    for row in rows:
        total = row["total_trades"] or 0
        wins = row["wins"] or 0
        result.append(
            {
                "session": row["session"] or "unknown",
                "total_trades": total,
                "win_rate": round((wins / total) * 100, 2) if total else 0.0,
                "total_pnl": _safe_float(row["total_pnl"]),
                "avg_rr": _safe_float(row["avg_rr"]),
            }
        )
    return result


def get_pair_performance(*, user) -> list[dict]:
    rows = (
        Trade.objects.filter(user=user)
        .values("pair")
        .annotate(
            total_trades=Count("id"),
            wins=Count("id", filter=Q(outcome=Trade.WIN)),
            total_pnl=Sum("pnl"),
            avg_rr=Avg("rr"),
        )
        .order_by("pair")
    )
    result = []
    for row in rows:
        total = row["total_trades"] or 0
        wins = row["wins"] or 0
        result.append(
            {
                "pair": row["pair"],
                "total_trades": total,
                "win_rate": round((wins / total) * 100, 2) if total else 0.0,
                "total_pnl": _safe_float(row["total_pnl"]),
                "avg_rr": _safe_float(row["avg_rr"]),
            }
        )
    return result


def get_pnl_calendar(*, user) -> list[dict]:
    rows = (
        Trade.objects.filter(user=user)
        .values("trade_date")
        .annotate(total_pnl=Sum("pnl"), total_trades=Count("id"))
        .order_by("trade_date")
    )
    return [
        {
            "date": row["trade_date"],
            "total_pnl": _safe_float(row["total_pnl"]),
            "total_trades": row["total_trades"],
        }
        for row in rows
    ]

