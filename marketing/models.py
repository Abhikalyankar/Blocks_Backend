from django.db import models

class Subscription(models.Model):
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    source = models.CharField(max_length=50, blank=True, help_text="Where the signup came from (e.g., footer)")

    def __str__(self):
        return self.email
