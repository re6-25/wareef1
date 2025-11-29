from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import CustomUser
from .services import send_welcome_email
from notifications.models import Notification
@receiver(post_save, sender=CustomUser)
def user_created(sender, instance, created, **kwargs):
    if created:
        if not instance.profile_image:
            instance.profile_image = "profiles/default.png"
            instance.save(update_fields=["profile_image"])
        send_welcome_email(instance)
        Notification.objects.create(
            user=instance,
            message=" أهلاً بك في منصة وريف",
            notification_type="system"
        )
