from django.db import models
from django.conf import settings

class Category(models.Model):
    id = models.SlugField(primary_key=True, max_length=40)
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    is_service = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class Brand(models.Model):
    name = models.CharField(max_length=120, unique=True)
    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    brand = models.ForeignKey(Brand, on_delete=models.SET_NULL, null=True, blank=True, related_name="products")
    price = models.DecimalField(max_digits=12, decimal_places=2)
    unit = models.CharField(max_length=60, default="unit")
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=4.5)
    reviews = models.PositiveIntegerField(default=0)
    in_stock = models.BooleanField(default=True)
    featured = models.BooleanField(default=False)
    image = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
