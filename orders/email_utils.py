"""Email utilities for order notifications."""
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings


def send_order_confirmation_email(order):
    """Send order confirmation email to customer."""
    subject = f'Order Confirmed - {order.order_number} | Aura Farms'

    # Plain text version
    message = f"""
Dear {order.full_name},

Thank you for your order with Aura Farms!

Order Number: {order.order_number}
Total Amount: Rs. {order.total_amount}
Payment Method: {order.get_payment_method_display()}
Status: {order.get_status_display()}

Items Ordered:
"""
    for item in order.items.all():
        message += f"  - {item.product_name} ({item.weight}kg x {item.quantity}) = Rs. {item.subtotal}\n"

    message += f"""
Delivery Address:
{order.address}
{order.city}, {order.state} - {order.pincode}

For any queries, contact us:
Phone: +91-9573-055-453
Email: info@aurafarms.com
WhatsApp: https://wa.me/919573055453

Thank you for choosing Aura Farms!
"""

    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[order.email],
            fail_silently=True,
        )
        return True
    except Exception:
        return False


def send_order_status_email(order):
    """Send order status update email."""
    subject = f'Order {order.order_number} - {order.get_status_display()} | Aura Farms'
    message = f"""
Dear {order.full_name},

Your order {order.order_number} has been updated.

New Status: {order.get_status_display()}
Total Amount: Rs. {order.total_amount}

Track your order at our website or contact us on WhatsApp: +91-9573-055-453

Thank you,
Aura Farms Team
"""
    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[order.email],
            fail_silently=True,
        )
        return True
    except Exception:
        return False
