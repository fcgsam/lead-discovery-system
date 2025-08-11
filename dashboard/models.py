# companies/models.py
from django.db import models

class Company(models.Model):
    name = models.CharField(max_length=255)
    website = models.URLField()
    funding_stage = models.CharField(max_length=50, choices=[
        ('Seed', 'Seed'),
        ('Series A', 'Series A'),
        ('Series B', 'Series B'),
        ('Series C+','Series C+'),
        ('Public','Public'),
    ])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Contact(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="contacts")
    name = models.CharField(max_length=255)
    title = models.CharField(max_length=255)
    email = models.EmailField()
    linkedin_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.company.name})"
