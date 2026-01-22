from django.db import models


class Address(models.Model):
    """Địa chỉ của khách hàng"""
    num = models.CharField(max_length=20, verbose_name="Số nhà")
    street = models.CharField(max_length=255, verbose_name="Đường")
    city = models.CharField(max_length=100, verbose_name="Thành phố")

    class Meta:
        verbose_name = "Địa chỉ"
        verbose_name_plural = "Địa chỉ"

    def __str__(self):
        return f"{self.num} {self.street}, {self.city}"


class Customer(models.Model):
    """Khách hàng"""
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=255, verbose_name="Tên")
    email = models.CharField(max_length=255, verbose_name="Email")
    password = models.CharField(max_length=255, verbose_name="Mật khẩu")
    address = models.ForeignKey(
        Address,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='customers',
        verbose_name="Địa chỉ"
    )

    class Meta:
        verbose_name = "Khách hàng"
        verbose_name_plural = "Khách hàng"

    def __str__(self):
        return self.name
