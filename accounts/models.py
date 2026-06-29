from django.db import models
from django.conf import settings


class UserProfile(models.Model):
    VENDOR = 'vendor'
    BUYER = 'buyer'
    ROLE_CHOICES = [(VENDOR, 'Vendor'), (BUYER, 'Buyer')]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='userprofile',
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    def is_vendor(self):
        return self.role == self.VENDOR

    def is_buyer(self):
        return self.role == self.BUYER

    def __str__(self):
        return f"{self.user.username} ({self.role})"


class ResetToken(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reset_tokens',
    )
    # Stored as SHA-256 hash; the raw token travels only in the email URL.
    token = models.CharField(max_length=64, unique=True)
    expiry_date = models.DateTimeField()
    used = models.BooleanField(default=False)

    def __str__(self):
        return f"ResetToken(user={self.user.username}, used={self.used})"
