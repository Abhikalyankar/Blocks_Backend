from django.db import models
from vendors.models import Professional, Vendor

class Service(models.Model):
    name = models.CharField(max_length=200)
    provider_name = models.CharField(max_length=200, help_text="Display name shown on cards")
    description = models.TextField(blank=True)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=4.5)
    reviews = models.PositiveIntegerField(default=0)
    price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    unit = models.CharField(max_length=60, default="per project")
    image = models.URLField(blank=True)
    location = models.CharField(max_length=200, blank=True)  # "Mumbai, Delhi"
    verified = models.BooleanField(default=True)
    experience = models.CharField(max_length=50, blank=True)  # "10+ years"
    projects = models.PositiveIntegerField(default=0)
    category_id = models.SlugField(max_length=40, default="architecture")
    professional = models.ForeignKey(Professional, null=True, blank=True, on_delete=models.SET_NULL, related_name="services")
    vendor = models.ForeignKey(Vendor, null=True, blank=True, on_delete=models.SET_NULL, related_name="services")

    def __str__(self):
        return self.name
