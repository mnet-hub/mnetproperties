from django.shortcuts import render
from .models import Property

def home(request):
    """Homepage showing all properties."""
    properties = Property.objects.all().order_by('-date_added')
    return render(request, 'properties/home.html', {'properties': properties})
