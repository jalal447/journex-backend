from django.conf import settings
from django.db import models


class Subscription(models.Model):
    ACTIVE = "active"
    CANCELED = "canceled"
    PAST_DUE = "past_due"
    STATUS_CHOICES = (
        (ACTIVE, "Active"),
        (CANCELED, "Canceled"),
        (PAST_DUE, "Past Due"),
    )

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="subscription")
    stripe_customer_id = models.CharField(max_length=255, blank=True)
    stripe_subscription_id = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default=ACTIVE)
    current_period_end = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"Subscription<{self.user_id}, {self.status}>"

