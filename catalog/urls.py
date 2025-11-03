from django.urls import path
from .views import CategoryListView, ProductListView, BrandListView, featured_products

urlpatterns = [
    path("categories/", CategoryListView.as_view(), name="categories"),
    path("brands/", BrandListView.as_view(), name="brands"),
    path("products/", ProductListView.as_view(), name="products"),
    path("products/featured/", featured_products, name="featured-products"),
]
