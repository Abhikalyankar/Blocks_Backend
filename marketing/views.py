from rest_framework import generics, permissions
from .models import Subscription
from .serializers import SubscriptionSerializer

class SubscribeView(generics.CreateAPIView):
    queryset = Subscription.objects.all()
    serializer_class = SubscriptionSerializer
    permission_classes = [permissions.AllowAny]
