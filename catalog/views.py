from rest_framework import generics, filters
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Category, Product, Brand
from .serializers import CategorySerializer, ProductSerializer, BrandSerializer

class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all().order_by("name")
    serializer_class = CategorySerializer

class ProductListView(generics.ListAPIView):
    serializer_class = ProductSerializer
    filter_backends = [filters.OrderingFilter, filters.SearchFilter]
    search_fields = ["name", "brand__name"]
    ordering_fields = ["price", "rating", "created_at"]

    def get_queryset(self):
        qs = Product.objects.select_related("category", "brand")
        category = self.request.query_params.get("category")
        if category:
            qs = qs.filter(category__id=category)
        brand = self.request.query_params.get("brand")
        if brand:
            qs = qs.filter(brand__name__iexact=brand)
        min_price = self.request.query_params.get("min_price")
        max_price = self.request.query_params.get("max_price")
        if min_price:
            qs = qs.filter(price__gte=min_price)
        if max_price:
            qs = qs.filter(price__lte=max_price)
        featured = self.request.query_params.get("featured")
        if featured in ("true","1","yes"):
            qs = qs.filter(featured=True)
        in_stock = self.request.query_params.get("in_stock")
        if in_stock in ("true","1","yes"):
            qs = qs.filter(in_stock=True)
        return qs.order_by("-created_at")

class BrandListView(generics.ListAPIView):
    queryset = Brand.objects.all().order_by("name")
    serializer_class = BrandSerializer

@api_view(["GET"])
def featured_products(request):
    qs = Product.objects.filter(featured=True)[:16]
    return Response(ProductSerializer(qs, many=True).data)
