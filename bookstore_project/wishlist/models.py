from django.db import models
from customer.models import Customer
from book.models import Book


class Wishlist(models.Model):
    customer = models.OneToOneField(Customer, on_delete=models.CASCADE, related_name='wishlist', verbose_name="Khach hang")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngay tao")

    class Meta:
        verbose_name = "Danh sach yeu thich"
        verbose_name_plural = "Danh sach yeu thich"

    def __str__(self):
        return f"Wishlist cua {self.customer.name}"


class WishlistItem(models.Model):
    wishlist = models.ForeignKey(Wishlist, on_delete=models.CASCADE, related_name='items', verbose_name="Wishlist")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='wishlist_items', verbose_name="Sach")
    added_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngay them")

    class Meta:
        verbose_name = "Sach yeu thich"
        verbose_name_plural = "Sach yeu thich"
        unique_together = ['wishlist', 'book']

    def __str__(self):
        return f"{self.book.title}"
