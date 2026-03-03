from datetime import timedelta

from django.conf import settings
from django.utils import timezone

from apps.subscriptions.constants import FREE_TIER_TRADE_LIMIT


def has_active_trial(user) -> bool:
    if not user or not getattr(user, "created_at", None):
        return False
    trial_end = user.created_at + timedelta(days=settings.TRIAL_DAYS)
    return timezone.now() <= trial_end


def is_pro_user(user) -> bool:
    return bool(user.is_premium or user.subscription_tier == "pro" or has_active_trial(user))


def get_trade_limit_for_user(user) -> int | None:
    if is_pro_user(user):
        return None
    return FREE_TIER_TRADE_LIMIT


def can_user_create_trade(user) -> bool:
    limit = get_trade_limit_for_user(user)
    if limit is None:
        return True
    return user.trades.count() < limit
