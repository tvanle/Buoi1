from django.contrib import admin
from .models import Supplier, InventoryStaff, Invoice, BookInvoice


class BookInvoiceInline(admin.TabularInline):
    model = BookInvoice
    extra = 0


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'email', 'phone', 'is_active']
    search_fields = ['name']


@admin.register(InventoryStaff)
class InventoryStaffAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'email', 'phone', 'is_active']
    search_fields = ['name']


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ['id', 'supplier', 'inventory_staff', 'total_price', 'status', 'created_at']
    list_filter = ['status']
    inlines = [BookInvoiceInline]
