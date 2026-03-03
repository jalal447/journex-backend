from django.contrib import admin

from .models import Subscription


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "status", "current_period_end", "updated_at")
    search_fields = ("user__email", "stripe_customer_id", "stripe_subscription_id")
    list_filter = ("status",)

