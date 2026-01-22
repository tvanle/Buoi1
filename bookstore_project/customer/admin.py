from django.contrib import admin
from .models import Customer, Address


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ['id', 'num', 'street', 'city']
    search_fields = ['street', 'city']


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'email', 'address']
    search_fields = ['name', 'email']
    list_filter = ['address__city']
