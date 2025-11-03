from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/auth/", include("users.urls")),
    path("api/catalog/", include("catalog.urls")),
    path("api/vendors/", include("vendors.urls")),
    path("api/orders/", include("orders.urls")),
    path("api/support/", include("support.urls")),
        path("api/marketing/", include("marketing.urls")),
        path("api/services/", include("services.urls")),
        path("api/stats/", include("analytics.urls")),
        path("api/testimonials/", include("testimonials.urls")),
]
