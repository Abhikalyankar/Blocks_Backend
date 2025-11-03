from django.urls import path
from .views import AddressListCreateView, OrderListView

urlpatterns = [
    path("addresses/", AddressListCreateView.as_view(), name="addresses"),
    path("my/", OrderListView.as_view(), name="my-orders"),
]
