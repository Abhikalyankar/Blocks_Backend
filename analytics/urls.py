from django.urls import path
from .views import overview_stats

urlpatterns = [
    path("overview/", overview_stats, name="overview-stats"),
]
