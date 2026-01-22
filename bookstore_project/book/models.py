from django.db import models


class Category(models.Model):
    """Thể loại sách"""
    type = models.CharField(max_length=100, verbose_name="Loại")

    class Meta:
        verbose_name = "Thể loại"
        verbose_name_plural = "Thể loại"

    def __str__(self):
        return self.type


class Book(models.Model):
    """Sách"""
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=255, verbose_name="Tiêu đề")
    author = models.CharField(max_length=255, verbose_name="Tác giả")
    stock = models.IntegerField(default=0, verbose_name="Số lượng tồn")
    price = models.FloatField(default=0.0, verbose_name="Giá")
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='books',
        verbose_name="Thể loại"
    )

    class Meta:
        verbose_name = "Sách"
        verbose_name_plural = "Sách"

    def __str__(self):
        return self.title

    def update_book(self, title=None, author=None, stock=None, price=None):
        """Cập nhật thông tin sách"""
        if title:
            self.title = title
        if author:
            self.author = author
        if stock is not None:
            self.stock = stock
        if price is not None:
            self.price = price
        self.save()
