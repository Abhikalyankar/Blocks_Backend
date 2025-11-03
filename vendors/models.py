from django.db import models

class Vendor(models.Model):
    name = models.CharField(max_length=200)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=4.7)
    location = models.CharField(max_length=120, blank=True)

    def __str__(self):
        return self.name

class Professional(models.Model):
    # individual or company via type field
    TYPE_CHOICES = [("individual","Individual"), ("company","Company")]
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default="individual")
    name = models.CharField(max_length=200)
    title = models.CharField(max_length=200, blank=True)
    specialty = models.CharField(max_length=200, blank=True)
    location = models.CharField(max_length=120, blank=True)
    experience_years = models.PositiveIntegerField(default=5)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=4.6)
    reviews = models.PositiveIntegerField(default=0)
    projects_completed = models.PositiveIntegerField(default=0)
    hourly_rate = models.CharField(max_length=50, blank=True)  # e.g., "₹2,500"
    verified = models.BooleanField(default=False)
    response_time = models.CharField(max_length=50, blank=True)
    availability = models.CharField(max_length=50, blank=True)
    bio = models.TextField(blank=True)
    image = models.URLField(blank=True)
    category_id = models.SlugField(max_length=40)  # architecture/interior/renovation
    city = models.CharField(max_length=120, blank=True)

    def __str__(self):
        return self.name

class ProfessionalCertification(models.Model):
    professional = models.ForeignKey(Professional, on_delete=models.CASCADE, related_name="certifications")
    name = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.professional.name} - {self.name}"

class ProfessionalPortfolio(models.Model):
    professional = models.ForeignKey(Professional, on_delete=models.CASCADE, related_name="portfolio")
    title = models.CharField(max_length=200)
    image = models.URLField()
    description = models.TextField(blank=True)
    year = models.CharField(max_length=10, blank=True)

    def __str__(self):
        return f"{self.professional.name} - {self.title}"

class ProfessionalReview(models.Model):
    professional = models.ForeignKey(Professional, on_delete=models.CASCADE, related_name="client_reviews")
    name = models.CharField(max_length=120)
    rating = models.PositiveSmallIntegerField(default=5)
    comment = models.TextField()
    date = models.CharField(max_length=40, blank=True)
    avatar = models.URLField(blank=True)

    def __str__(self):
        return f"Review for {self.professional.name} by {self.name}"
