from rest_framework import serializers
from .models import Vendor, Professional, ProfessionalCertification, ProfessionalPortfolio, ProfessionalReview

class VendorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vendor
        fields = ("id", "name", "rating", "location")

class ProfessionalCertificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfessionalCertification
        fields = ("id","name")

class ProfessionalPortfolioSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfessionalPortfolio
        fields = ("id","title","image","description","year")

class ProfessionalReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfessionalReview
        fields = ("id","name","rating","comment","date","avatar")

class ProfessionalListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Professional
        fields = ("id","type","name","title","specialty","location","experience_years","rating","projects_completed","hourly_rate","verified","category_id","city","image")

class ProfessionalDetailSerializer(serializers.ModelSerializer):
    certifications = ProfessionalCertificationSerializer(many=True, read_only=True)
    portfolio = ProfessionalPortfolioSerializer(many=True, read_only=True)
    client_reviews = ProfessionalReviewSerializer(many=True, read_only=True)

    class Meta:
        model = Professional
        fields = ("id","type","name","title","specialty","location","experience_years","rating","reviews","projects_completed","hourly_rate","verified","response_time","availability","bio","image","category_id","city","certifications","portfolio","client_reviews")
