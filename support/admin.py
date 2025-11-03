from django.contrib import admin
from .models import ContactMessage
@admin.register(ContactMessage)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("id","first_name","email","subject","created_at")
    search_fields = ("first_name","email","subject")
