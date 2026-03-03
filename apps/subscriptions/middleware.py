from .services import get_trade_limit_for_user, is_pro_user


class SubscriptionContextMiddleware:
    """
    Future-ready middleware to attach subscription context for request-scoped checks.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.subscription_context = {"is_pro": False, "trade_limit": None}
        user = getattr(request, "user", None)
        if user and user.is_authenticated:
            request.subscription_context = {
                "is_pro": is_pro_user(user),
                "trade_limit": get_trade_limit_for_user(user),
            }
        return self.get_response(request)

