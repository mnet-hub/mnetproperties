from django.db import models

# Each property you list (rental, commercial, etc.)
class Property(models.Model):
    PROPERTY_TYPES = [
        ('rental', 'Rental'),
        ('commercial', 'Commercial'),
    ]

    title = models.CharField(max_length=200)  # e.g. "2 Bedroom Apartment in Kakamega"
    description = models.TextField()  # detailed info
    location = models.CharField(max_length=200)  # e.g. "Kakamega Town, Western Kenya"
    price = models.DecimalField(max_digits=10, decimal_places=2)  # e.g. 25000.00
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPES)
    image = models.ImageField(upload_to='property_images/', blank=True, null=True)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
