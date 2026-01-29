from django.db import models
from customer.models import Customer
from book.models import Book


class Review(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='reviews', verbose_name="Khach hang")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='reviews', verbose_name="Sach")
    score = models.FloatField(verbose_name="Diem (1-5)")
    comment = models.TextField(blank=True, null=True, verbose_name="Binh luan")
    is_approved = models.BooleanField(default=True, verbose_name="Da duyet")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngay tao")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Ngay cap nhat")

    class Meta:
        verbose_name = "Danh gia"
        verbose_name_plural = "Danh gia"
        unique_together = ['customer', 'book']

    def __str__(self):
        return f"{self.customer.name} - {self.book.title} ({self.score})"
