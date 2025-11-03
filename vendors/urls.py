from django.urls import path
from .views import (
    VendorListView,
    ProfessionalListView,
    ProfessionalDetailView,
    vendor_dashboard,
)

urlpatterns = [
    path("", VendorListView.as_view(), name="vendors"),
    path("dashboard/<int:vendor_id>/", vendor_dashboard, name="vendor-dashboard"),
    path("professionals/", ProfessionalListView.as_view(), name="professionals"),
    path("professionals/<int:id>/", ProfessionalDetailView.as_view(), name="professional-detail"),
]
