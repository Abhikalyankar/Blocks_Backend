from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from vendors.models import Vendor, Professional
from orders.models import Order

@api_view(["GET"])
@permission_classes([AllowAny])
def overview_stats(request):
    suppliers = Vendor.objects.count()
    contractors = Professional.objects.count()
    orders_value = Order.objects.exclude(total_amount=None).values_list("total_amount", flat=True)
    total_val = sum(orders_value) if orders_value else 0
    data = {
        "suppliers": suppliers or 10000,
        "contractors": contractors or 50000,
        "orders_value": int(total_val) or 5000000000,  # ₹500 Cr baseline
        "states": 28,
    }
    return Response(data)
