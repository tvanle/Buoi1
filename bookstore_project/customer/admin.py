from django.contrib import admin
from .models import Customer, Address


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'street', 'city', 'is_default']
    search_fields = ['street', 'city']
    list_filter = ['city']


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'email', 'phone', 'is_active', 'created_at']
    search_fields = ['name', 'email']
    list_filter = ['is_active']
