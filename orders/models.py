from django.db import models
from django.conf import settings
from catalog.models import Product

class Address(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="addresses")
    line1 = models.CharField(max_length=200)
    line2 = models.CharField(max_length=200, blank=True)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=50, default="India")

    def __str__(self):
        return f"{self.line1}, {self.city}"

class Order(models.Model):
    STATUS_CHOICES = [
        ("processing","Processing"),
        ("in_transit","In Transit"),
        ("delivered","Delivered"),
        ("cancelled","Cancelled"),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="orders")
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="processing")
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def recalc(self):
        self.total_amount = sum(i.quantity * i.price for i in self.items.all())
        self.save(update_fields=["total_amount"])

    def __str__(self):
        return f"Order #{self.id} by {self.user_id}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.product} x {self.quantity}"
