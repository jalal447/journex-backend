from django.contrib.auth import get_user_model
from django.db.models.signals import pre_save
from django.dispatch import receiver


User = get_user_model()


@receiver(pre_save, sender=User)
def sync_is_premium_with_tier(sender, instance, **kwargs):
    instance.is_premium = instance.subscription_tier == "pro"

