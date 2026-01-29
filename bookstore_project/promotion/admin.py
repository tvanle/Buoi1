from django.contrib import admin
from .models import Promotion, BookPromotion, DiscountCode


class BookPromotionInline(admin.TabularInline):
    model = BookPromotion
    extra = 0


@admin.register(Promotion)
class PromotionAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'start_date', 'end_date', 'is_active']
    list_filter = ['is_active']
    inlines = [BookPromotionInline]


@admin.register(BookPromotion)
class BookPromotionAdmin(admin.ModelAdmin):
    list_display = ['id', 'book', 'promotion', 'discount_percent', 'quantity']


@admin.register(DiscountCode)
class DiscountCodeAdmin(admin.ModelAdmin):
    list_display = ['id', 'code', 'discount_percent', 'discount_amount', 'quantity', 'used_count', 'status']
    list_filter = ['status']
    search_fields = ['code']
