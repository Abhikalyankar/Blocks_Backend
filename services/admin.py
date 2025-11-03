from django.contrib import admin
from .models import Service

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("id","name","provider_name","rating","price","category_id","verified")
    list_filter = ("category_id","verified")
    search_fields = ("name","provider_name","location")
