from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'book', 'score', 'is_approved', 'created_at']
    list_filter = ['is_approved', 'score']
    search_fields = ['customer__name', 'book__title']
    list_editable = ['is_approved']
