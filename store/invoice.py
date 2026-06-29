"""Build and send an order invoice email."""

from django.core.mail import EmailMessage
from django.conf import settings


def send_invoice(order, request):
    items = order.items.all()
    lines = [
        f"  {item.quantity}x {item.product_name}  @  R{item.unit_price:.2f}  =  R{item.subtotal():.2f}"
        for item in items
    ]
    body = (
        f"Hi {order.buyer.username},\n\n"
        f"Thank you for your order!\n\n"
        f"Order #{order.pk}  —  {order.created_at.strftime('%Y-%m-%d %H:%M UTC')}\n"
        f"{'─' * 50}\n"
        + "\n".join(lines)
        + f"\n{'─' * 50}\n"
        f"Total: R{order.total:.2f}\n\n"
        f"We hope you enjoy your purchase.\n"
        f"— The eCommerce Team"
    )
    email = EmailMessage(
        subject=f"Your Order #{order.pk} Invoice",
        body=body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[order.buyer.email],
    )
    email.send(fail_silently=True)
