
from django.contrib import admin
from .models import Testimonial

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("id","name","role","company","rating","created_at")
    search_fields = ("name","company")
