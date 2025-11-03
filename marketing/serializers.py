from rest_framework import serializers
from .models import Subscription

class SubscriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subscription
        fields = ("id","email","created_at","source")

    def validate_email(self, value):
        return value.lower().strip()
