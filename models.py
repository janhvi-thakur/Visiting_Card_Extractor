from django.db import models

# Create your models here.

class BusinessCard(models.Model):
    uploaded_image = models.ImageField(upload_to="cards/")
    raw_text = models.TextField(blank=True)

    name = models.CharField(max_length=255, blank=True)
    designation = models.CharField(max_length=255, blank=True)

    phone_numbers = models.CharField(max_length=500, blank=True)
    emails = models.CharField(max_length=500, blank=True)
    website = models.CharField(max_length=255, blank=True)

    address = models.TextField(blank=True)
    summary = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name or f"Card {self.id}"
