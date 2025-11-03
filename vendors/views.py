from rest_framework import generics, filters
from .models import Vendor, Professional
from .serializers import VendorSerializer, ProfessionalListSerializer, ProfessionalDetailSerializer

class VendorListView(generics.ListAPIView):
    queryset = Vendor.objects.all().order_by("-rating")
    serializer_class = VendorSerializer

class ProfessionalListView(generics.ListAPIView):
    serializer_class = ProfessionalListSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name","title","specialty","city"]
    ordering_fields = ["rating","experience_years","projects_completed"]

    def get_queryset(self):
        qs = Professional.objects.all()
        category = self.request.query_params.get("category")
        if category:
            qs = qs.filter(category_id=category)
        type_ = self.request.query_params.get("type")
        if type_ in ("individual","company"):
            qs = qs.filter(type=type_)
        return qs.order_by("-rating")

class ProfessionalDetailView(generics.RetrieveAPIView):
    queryset = Professional.objects.all()
    serializer_class = ProfessionalDetailSerializer
    lookup_field = "id"


from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny

@api_view(["GET"])
@permission_classes([AllowAny])
def vendor_dashboard(request, vendor_id):
    sample_sales = [
        {"month": "Jan", "sales": 45000},
        {"month": "Feb", "sales": 52000},
        {"month": "Mar", "sales": 48000},
        {"month": "Apr", "sales": 61000},
        {"month": "May", "sales": 58000},
        {"month": "Jun", "sales": 67000},
    ]
    sample_revenue = [
        {"month": "Jan", "revenue": 125000},
        {"month": "Feb", "revenue": 142000},
        {"month": "Mar", "revenue": 138000},
        {"month": "Apr", "revenue": 165000},
        {"month": "May", "revenue": 158000},
        {"month": "Jun", "revenue": 182000},
    ]
    sample_orders = [
        {"id": "#BB-12345", "customer": "Rajesh Kumar", "product": "UltraTech Cement", "amount": 38500, "status": "Pending"},
        {"id": "#BB-12344", "customer": "Priya Sharma", "product": "TMT Steel Bars", "amount": 58500, "status": "Shipped"},
        {"id": "#BB-12343", "customer": "Amit Patel", "product": "Asian Paints", "amount": 14550, "status": "Delivered"},
        {"id": "#BB-12342", "customer": "Sunita Reddy", "product": "Kajaria Tiles", "amount": 24250, "status": "Processing"},
    ]
    data = {
        "vendor": f"Vendor #{vendor_id}",
        "sales_total": 670000,
        "orders": 248,
        "rating": 4.8,
        "performance": 94,
        "sales_chart": sample_sales,
        "revenue_chart": sample_revenue,
        "recent_orders": sample_orders,
    }
    return Response(data)
