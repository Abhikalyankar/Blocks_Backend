from rest_framework import generics, filters, permissions
from .models import Service
from .serializers import ServiceSerializer

class ServiceListView(generics.ListAPIView):
    serializer_class = ServiceSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name","provider_name","location","category_id"]
    ordering_fields = ["price","rating","projects"]

    def get_queryset(self):
        qs = Service.objects.all()
        category = self.request.query_params.get("category")
        if category:
            qs = qs.filter(category_id=category)
        verified = self.request.query_params.get("verified")
        if verified in ("true","1","yes"):
            qs = qs.filter(verified=True)
        return qs.order_by("-rating")

class ServiceDetailView(generics.RetrieveAPIView):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    lookup_field = "id"
