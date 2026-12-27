from django.dispatch import receiver
from django.db.models.signals import post_save
from .models import CustomUser, UserProfile

@receiver(post_save, sender=CustomUser)
def create_profile(sender, instance, created, **kwargs):
    if created:
        profile = UserProfile.objects.create(user=instance)
        print(f"profile for {instance.username} created")
    else:
        print("user don't created")