import secrets, string
from django.contrib.auth import get_user_model
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver

User = get_user_model()

def _anon():
    pool = string.ascii_lowercase + string.digits
    return "foodie-" + "".join(secrets.choice(pool) for _ in range(6))

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    google_sub = models.CharField(max_length=64, unique=True, null=True, blank=True)
    is_verified = models.BooleanField(default=False)
    anon_handle = models.SlugField(max_length=40, unique=True, default=_anon)

    def public(self):
        return {"anon_handle": self.anon_handle}

@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created and not hasattr(instance, "profile"):
        UserProfile.objects.create(user=instance)
