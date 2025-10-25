from django.db import models
from django.contrib.auth.models import User


# 1️⃣ Landlord model
class Landlord(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)

    def __str__(self):
        return self.full_name


# 2️⃣ Property model — e.g., “Riverside Apartments”, “Chevas House”
class Property(models.Model):
    PROPERTY_TYPES = [
        ('rental', 'Rental'),
        ('commercial', 'Commercial'),
    ]

    landlord = models.ForeignKey(Landlord, on_delete=models.CASCADE, related_name='properties')
    title = models.CharField(max_length=200)  # e.g., "Riverside Apartments"
    description = models.TextField(blank=True)
    location = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPES)
    image = models.ImageField(upload_to='property_images/', blank=True, null=True)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# 3️⃣ Tenant model — tenants live in specific properties
class Tenant(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='tenants')
    name = models.CharField(max_length=100)
    residence = models.CharField(max_length=100)
    rent_payable = models.DecimalField(max_digits=10, decimal_places=2)
    tenancy_start = models.DateField()
    current_bill = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    phone_number = models.CharField(max_length=20, blank=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return self.name
