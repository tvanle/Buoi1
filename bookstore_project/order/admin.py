from django.contrib import admin
from .models import Order, BookOrdered, Payment, Shipping


class BookOrderedInline(admin.TabularInline):
    model = BookOrdered
    extra = 0
    readonly_fields = ['get_subtotal']

    def get_subtotal(self, obj):
        return obj.get_subtotal()
    get_subtotal.short_description = 'Thanh tien'


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'total_price', 'discount_amount', 'final_price', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['customer__name', 'customer__email']
    inlines = [BookOrderedInline]
    list_editable = ['status']


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['id', 'order', 'method_name', 'status', 'amount', 'paid_at']
    list_filter = ['method_name', 'status']


@admin.register(Shipping)
class ShippingAdmin(admin.ModelAdmin):
    list_display = ['id', 'order', 'method_name', 'fee', 'status', 'tracking_number']
    list_filter = ['method_name', 'status']
