from django.contrib import admin
from .models import Vendor, Professional, ProfessionalCertification, ProfessionalPortfolio, ProfessionalReview

@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = ("id","name","rating","location")
    search_fields = ("name","location")

class CertificationInline(admin.TabularInline):
    model = ProfessionalCertification
    extra = 0

class PortfolioInline(admin.TabularInline):
    model = ProfessionalPortfolio
    extra = 0

class ReviewInline(admin.TabularInline):
    model = ProfessionalReview
    extra = 0

@admin.register(Professional)
class ProfessionalAdmin(admin.ModelAdmin):
    list_display = ("id","name","type","category_id","rating","experience_years","city")
    list_filter = ("type","category_id","city")
    search_fields = ("name","title","specialty","city")
    inlines = [CertificationInline, PortfolioInline, ReviewInline]
