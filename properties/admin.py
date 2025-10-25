from django.contrib import admin
from .models import Landlord, Property, Tenant


@admin.register(Landlord)
class LandlordAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'phone', 'email')


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ('title', 'property_type', 'location', 'price', 'date_added')
    search_fields = ('title', 'location', 'property_type')


@admin.register(Tenant)
class TenantAdmin(admin.ModelAdmin):
    list_display = ('name', 'property', 'residence', 'rent_payable', 'tenancy_start', 'current_bill')
    list_filter = ('property',)
    search_fields = ('name', 'residence')
