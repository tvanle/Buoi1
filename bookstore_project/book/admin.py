from django.contrib import admin
from .models import Book, Category, Author, Publisher


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'email', 'phone']
    search_fields = ['name', 'email']


@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'email', 'phone']
    search_fields = ['name']


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'type', 'description']
    search_fields = ['type']


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'author', 'publisher', 'category', 'price', 'stock', 'is_active']
    search_fields = ['title']
    list_filter = ['category', 'author', 'publisher', 'is_active']
    list_editable = ['price', 'stock', 'is_active']
