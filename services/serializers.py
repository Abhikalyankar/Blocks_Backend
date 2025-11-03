from rest_framework import serializers
from .models import Service

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ("id","name","provider_name","description","rating","reviews","price","unit","image","location","verified","experience","projects","category_id","professional","vendor")
