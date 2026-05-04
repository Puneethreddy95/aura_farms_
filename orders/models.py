import uuid
from django.db import models
from django.contrib.auth.models import User
from products.models import Product


class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    session_key = models.CharField(max_length=40, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        if self.user:
            return f'Cart - {self.user.username}'
        return f'Cart - Guest ({self.session_key[:8]})'

    @property
    def total_items(self):
        return sum(item.quantity for item in self.items.all())

    @property
    def total_price(self):
        return sum(item.subtotal for item in self.items.all())


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    weight = models.CharField(max_length=10, default='1', help_text='Weight in kg')
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('cart', 'product', 'weight')

    def __str__(self):
        return f'{self.product.name} x {self.quantity} ({self.weight}kg)'

    @property
    def subtotal(self):
        if self.product and self.quantity and self.weight:
            return self.product.price * self.quantity * int(self.weight)
        return 0


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]

    PAYMENT_CHOICES = [
        ('cod', 'Cash on Delivery'),
        ('upi', 'UPI'),
        ('whatsapp', 'WhatsApp Order'),
    ]

    PAYMENT_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('failed', 'Failed'),
    ]

    order_number = models.CharField(max_length=20, unique=True, editable=False)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='orders')
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES, default='cod')
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='pending')
    upi_transaction_id = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Order {self.order_number}'

    def save(self, *args, **kwargs):
        if not self.order_number:
            self.order_number = f'AF-{uuid.uuid4().hex[:8].upper()}'
        super().save(*args, **kwargs)

    @property
    def status_percentage(self):
        status_map = {
            'pending': 10,
            'confirmed': 30,
            'processing': 50,
            'shipped': 75,
            'delivered': 100,
            'cancelled': 0,
        }
        return status_map.get(self.status, 0)

    @property
    def upi_payment_link(self):
        """Generate UPI deep link for payment."""
        upi_id = "9573055453@ybl"  # Aura Farms UPI ID
        amount = f"{self.total_amount:.2f}"
        name = "Aura Farms"
        note = f"Order {self.order_number}"
        return f"upi://pay?pa={upi_id}&pn={name}&am={amount}&tn={note}&cu=INR"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    product_name = models.CharField(max_length=200)
    quantity = models.PositiveIntegerField()
    weight = models.CharField(max_length=10, default='1')
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text='Price per kg at time of purchase')

    def __str__(self):
        return f'{self.product_name} x {self.quantity} ({self.weight}kg)'

    @property
    def subtotal(self):
        if self.price is not None and self.quantity is not None and self.weight:
            return self.price * self.quantity * int(self.weight)
        return 0


class Wishlist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='wishlist')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product')
        ordering = ['-added_at']

    def __str__(self):
        return f'{self.user.username} - {self.product.name}'
