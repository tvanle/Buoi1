from django.db import models
from book.models import Book


class Promotion(models.Model):
    name = models.CharField(max_length=255, verbose_name="Ten CTKM")
    description = models.TextField(blank=True, null=True, verbose_name="Mo ta")
    start_date = models.DateField(verbose_name="Ngay bat dau")
    end_date = models.DateField(verbose_name="Ngay ket thuc")
    is_active = models.BooleanField(default=True, verbose_name="Hoat dong")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngay tao")

    class Meta:
        verbose_name = "Chuong trinh khuyen mai"
        verbose_name_plural = "Khuyen mai"

    def __str__(self):
        return self.name

    def is_valid(self):
        from django.utils import timezone
        today = timezone.now().date()
        return self.is_active and self.start_date <= today <= self.end_date


class BookPromotion(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='promotions', verbose_name="Sach")
    promotion = models.ForeignKey(Promotion, on_delete=models.CASCADE, related_name='book_promotions', verbose_name="CTKM")
    quantity = models.IntegerField(default=0, verbose_name="SL ap dung")
    discount_percent = models.FloatField(default=0, verbose_name="% giam")

    class Meta:
        verbose_name = "Sach khuyen mai"
        verbose_name_plural = "Sach khuyen mai"

    def __str__(self):
        return f"{self.book.title} - {self.discount_percent}%"

    def get_discounted_price(self):
        return self.book.price * (1 - self.discount_percent / 100)


class DiscountCode(models.Model):
    STATUS_CHOICES = [
        ('active', 'Hoat dong'),
        ('expired', 'Het han'),
        ('used', 'Da dung het'),
    ]

    code = models.CharField(max_length=50, unique=True, verbose_name="Ma giam gia")
    discount_percent = models.FloatField(default=0, blank=True, null=True, verbose_name="% giam")
    discount_amount = models.FloatField(default=0, blank=True, null=True, verbose_name="So tien giam (VND)")
    min_order_value = models.FloatField(default=0, verbose_name="Don toi thieu")
    max_discount = models.FloatField(blank=True, null=True, verbose_name="Giam toi da")
    quantity = models.IntegerField(default=1, verbose_name="Tong SL ma")
    used_count = models.IntegerField(default=0, verbose_name="Da su dung")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active', verbose_name="Trang thai")
    start_date = models.DateTimeField(verbose_name="Ngay bat dau")
    end_date = models.DateTimeField(verbose_name="Ngay ket thuc")

    class Meta:
        verbose_name = "Ma giam gia"
        verbose_name_plural = "Ma giam gia"

    def __str__(self):
        return self.code

    def is_valid(self):
        from django.utils import timezone
        now = timezone.now()
        return (self.status == 'active' and
                self.start_date <= now <= self.end_date and
                self.used_count < self.quantity)

    def apply(self, order_total):
        if order_total < self.min_order_value:
            return 0
        if self.discount_percent:
            discount = order_total * self.discount_percent / 100
        else:
            discount = self.discount_amount or 0
        if self.max_discount:
            discount = min(discount, self.max_discount)
        return discount

    def use(self):
        self.used_count += 1
        if self.used_count >= self.quantity:
            self.status = 'used'
        self.save()
