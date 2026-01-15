from django.contrib import admin
from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('id', 'userName', 'phoneNumber', 'dob')
    search_fields = ('userName', 'phoneNumber')
    list_filter = ('dob',)
