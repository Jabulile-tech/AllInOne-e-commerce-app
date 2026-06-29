import secrets
import hashlib
from datetime import timedelta
from django.utils import timezone
from django.core.mail import EmailMessage
from django.conf import settings
from .models import ResetToken


def _hash_token(raw_token: str) -> str:
    return hashlib.sha256(raw_token.encode()).hexdigest()


def generate_reset_token(user) -> str:
    """Create a ResetToken record and return the raw (unhashed) token."""
    raw = secrets.token_urlsafe(32)
    hashed = _hash_token(raw)
    ResetToken.objects.filter(user=user, used=False).delete()  # invalidate old tokens
    ResetToken.objects.create(
        user=user,
        token=hashed,
        expiry_date=timezone.now() + timedelta(minutes=15),
    )
    return raw


def build_reset_email(user, raw_token, request) -> EmailMessage:
    reset_url = request.build_absolute_uri(f'/accounts/reset/{raw_token}/')
    subject = 'Password Reset Request'
    body = (
        f"Hi {user.username},\n\n"
        f"Click the link below to reset your password. "
        f"The link expires in 15 minutes.\n\n"
        f"{reset_url}\n\n"
        f"If you did not request a reset, you can ignore this email."
    )
    return EmailMessage(subject, body, settings.DEFAULT_FROM_EMAIL, [user.email])


def verify_reset_token(raw_token):
    """
    Returns the ResetToken instance if valid, else raises ResetToken.DoesNotExist
    or returns None for expired/used tokens (sets a 'reason' attribute).
    """
    hashed = _hash_token(raw_token)
    try:
        token_obj = ResetToken.objects.get(token=hashed)
    except ResetToken.DoesNotExist:
        return None, 'invalid'

    if token_obj.used:
        return None, 'invalid'

    if token_obj.expiry_date < timezone.now():
        token_obj.delete()
        return None, 'expired'

    return token_obj, None
