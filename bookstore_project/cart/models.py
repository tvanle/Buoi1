from django.db import models
from customer.models import Customer
from book.models import Book


class Cart(models.Model):
    """Giỏ hàng"""
    id = models.AutoField(primary_key=True)
    customer = models.OneToOneField(
        Customer,
        on_delete=models.CASCADE,
        related_name='cart',
        verbose_name="Khách hàng"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngày tạo")

    class Meta:
        verbose_name = "Giỏ hàng"
        verbose_name_plural = "Giỏ hàng"

    def __str__(self):
        return f"Giỏ hàng của {self.customer.name}"

    def add_to_cart(self, book, quantity=1):
        """Thêm sách vào giỏ hàng"""
        cart_item, created = CartItem.objects.get_or_create(
            cart=self,
            book=book,
            defaults={'quantity': quantity}
        )
        if not created:
            cart_item.quantity += quantity
            cart_item.save()
        return cart_item


class CartItem(models.Model):
    """Chi tiết giỏ hàng"""
    id = models.AutoField(primary_key=True)
    cart = models.ForeignKey(
        Cart,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name="Giỏ hàng"
    )
    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name='cart_items',
        verbose_name="Sách"
    )
    quantity = models.IntegerField(default=1, verbose_name="Số lượng")

    class Meta:
        verbose_name = "Chi tiết giỏ hàng"
        verbose_name_plural = "Chi tiết giỏ hàng"
        unique_together = ['cart', 'book']

    def __str__(self):
        return f"{self.book.title} x {self.quantity}"
