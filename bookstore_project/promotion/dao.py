from .models import Promotion, BookPromotion, DiscountCode
from django.utils import timezone


class PromotionDAO:
    @staticmethod
    def get_active():
        today = timezone.now().date()
        return Promotion.objects.filter(is_active=True, start_date__lte=today, end_date__gte=today)

    @staticmethod
    def get_discounted_books():
        active_promos = PromotionDAO.get_active()
        return BookPromotion.objects.filter(promotion__in=active_promos)

    @staticmethod
    def validate_discount_code(code):
        try:
            dc = DiscountCode.objects.get(code=code)
            if dc.is_valid():
                return dc
            return None
        except DiscountCode.DoesNotExist:
            return None

    @staticmethod
    def apply_discount_code(code, order_total):
        dc = PromotionDAO.validate_discount_code(code)
        if dc:
            return dc.apply(order_total)
        return 0
