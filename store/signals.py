from django.db.models.signals import m2m_changed
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import Order


@receiver(m2m_changed, sender=Order.items.through)
def send_order_email(sender, instance, action, **kwargs):
    if action == "post_add":
        items = ", ".join(i.name for i in instance.items.all())
        message = f"""
                    Order #{instance.id}
                    Items: {items}
                    Total: {instance.total_price}
                """
        send_mail(
            subject="Your order details",
            message=message,
            from_email="jumajanovmiras@gmail.com",
            recipient_list=[instance.email],
        )
