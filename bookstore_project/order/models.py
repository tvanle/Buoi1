from django.db import models
from customer.models import Customer, Address
from book.models import Book


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Cho xu ly'),
        ('confirmed', 'Da xac nhan'),
        ('processing', 'Dang xu ly'),
        ('shipping', 'Dang giao hang'),
        ('delivered', 'Da giao hang'),
        ('cancelled', 'Da huy'),
        ('returned', 'Da tra hang'),
    ]

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='orders', verbose_name="Khach hang")
    shipping_address = models.ForeignKey(Address, on_delete=models.SET_NULL, null=True, verbose_name="Dia chi giao")
    total_price = models.FloatField(default=0, verbose_name="Tong tien")
    discount_amount = models.FloatField(default=0, verbose_name="Giam gia")
    shipping_fee = models.FloatField(default=0, verbose_name="Phi van chuyen")
    final_price = models.FloatField(default=0, verbose_name="Thanh tien")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Trang thai")
    note = models.TextField(blank=True, null=True, verbose_name="Ghi chu")
    payment_date = models.DateTimeField(blank=True, null=True, verbose_name="Ngay thanh toan")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngay tao")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Ngay cap nhat")

    class Meta:
        verbose_name = "Don hang"
        verbose_name_plural = "Don hang"
        ordering = ['-created_at']

    def __str__(self):
        return f"DH-{self.id} ({self.customer.name})"

    def calculate_total(self):
        total = sum(item.get_subtotal() for item in self.items.all())
        self.total_price = total
        self.final_price = total - self.discount_amount + self.shipping_fee
        self.save()
        return self.final_price

    def cancel_order(self):
        if self.status in ('pending', 'confirmed'):
            self.status = 'cancelled'
            self.save()
            for item in self.items.all():
                item.book.increase_stock(item.quantity)
            return True
        return False


class BookOrdered(models.Model):
    """Chi tiet don hang"""
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name="Don hang")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='ordered_items', verbose_name="Sach")
    quantity = models.IntegerField(default=1, verbose_name="So luong")
    price = models.FloatField(verbose_name="Gia tai thoi diem mua")

    class Meta:
        verbose_name = "Chi tiet don hang"
        verbose_name_plural = "Chi tiet don hang"

    def __str__(self):
        return f"{self.book.title} x {self.quantity}"

    def get_subtotal(self):
        return self.price * self.quantity


class Payment(models.Model):
    METHOD_CHOICES = [
        ('cod', 'Thanh toan khi nhan hang'),
        ('bank_transfer', 'Chuyen khoan ngan hang'),
        ('e_wallet', 'Vi dien tu'),
    ]
    STATUS_CHOICES = [
        ('pending', 'Cho thanh toan'),
        ('completed', 'Da thanh toan'),
        ('failed', 'That bai'),
        ('refunded', 'Da hoan tien'),
    ]

    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='payment', verbose_name="Don hang")
    method_name = models.CharField(max_length=50, choices=METHOD_CHOICES, verbose_name="Phuong thuc")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Trang thai")
    amount = models.FloatField(default=0, verbose_name="So tien")
    transaction_id = models.CharField(max_length=100, blank=True, null=True, verbose_name="Ma giao dich")
    paid_at = models.DateTimeField(blank=True, null=True, verbose_name="Thoi diem TT")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngay tao")

    class Meta:
        verbose_name = "Thanh toan"
        verbose_name_plural = "Thanh toan"

    def __str__(self):
        return f"TT-{self.id} ({self.get_method_name_display()})"


class Shipping(models.Model):
    METHOD_CHOICES = [
        ('standard', 'Tieu chuan (30,000d)'),
        ('express', 'Nhanh (50,000d)'),
        ('same_day', 'Hoa toc (80,000d)'),
    ]
    STATUS_CHOICES = [
        ('preparing', 'Dang chuan bi'),
        ('shipped', 'Da gui hang'),
        ('in_transit', 'Dang van chuyen'),
        ('delivered', 'Da giao'),
    ]
    SHIPPING_FEES = {
        'standard': 30000,
        'express': 50000,
        'same_day': 80000,
    }

    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='shipping', verbose_name="Don hang")
    method_name = models.CharField(max_length=50, choices=METHOD_CHOICES, default='standard', verbose_name="Phuong thuc")
    fee = models.FloatField(default=30000, verbose_name="Phi van chuyen")
    tracking_number = models.CharField(max_length=100, blank=True, null=True, verbose_name="Ma van don")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='preparing', verbose_name="Trang thai")
    estimated_date = models.DateField(blank=True, null=True, verbose_name="Ngay du kien")
    shipped_at = models.DateTimeField(blank=True, null=True, verbose_name="Ngay gui")
    delivered_at = models.DateTimeField(blank=True, null=True, verbose_name="Ngay giao")

    class Meta:
        verbose_name = "Van chuyen"
        verbose_name_plural = "Van chuyen"

    def __str__(self):
        return f"VC-{self.id} ({self.get_method_name_display()})"
