from django.contrib import admin
from .models import Book, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'type']
    search_fields = ['type']


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'author', 'stock', 'price', 'category']
    search_fields = ['title', 'author']
    list_filter = ['category']
