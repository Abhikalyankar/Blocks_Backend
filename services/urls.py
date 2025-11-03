from django.urls import path
from .views import ServiceListView, ServiceDetailView

urlpatterns = [
    path("", ServiceListView.as_view(), name="services-list"),
    path("<int:id>/", ServiceDetailView.as_view(), name="services-detail"),
]
