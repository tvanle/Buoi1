from django.db import models
from django.contrib.auth.hashers import make_password, check_password


class Customer(models.Model):
    """Khach hang"""
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=255, verbose_name="Ten")
    email = models.EmailField(unique=True, verbose_name="Email")
    password = models.CharField(max_length=255, verbose_name="Mat khau")
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="SDT")
    date_of_birth = models.DateField(blank=True, null=True, verbose_name="Ngay sinh")
    is_active = models.BooleanField(default=True, verbose_name="Hoat dong")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngay tao")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Ngay cap nhat")

    class Meta:
        verbose_name = "Khach hang"
        verbose_name_plural = "Khach hang"

    def __str__(self):
        return self.name

    def set_password(self, raw_password):
        self.password = make_password(raw_password)
        self.save()

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)


class Address(models.Model):
    """Dia chi giao hang"""
    customer = models.ForeignKey(
        Customer, on_delete=models.CASCADE,
        related_name='addresses', verbose_name="Khach hang"
    )
    num = models.CharField(max_length=20, verbose_name="So nha", blank=True, null=True)
    street = models.CharField(max_length=255, verbose_name="Duong")
    ward = models.CharField(max_length=100, blank=True, null=True, verbose_name="Phuong/Xa")
    district = models.CharField(max_length=100, blank=True, null=True, verbose_name="Quan/Huyen")
    city = models.CharField(max_length=100, verbose_name="Tinh/TP")
    is_default = models.BooleanField(default=False, verbose_name="Mac dinh")

    class Meta:
        verbose_name = "Dia chi"
        verbose_name_plural = "Dia chi"

    def __str__(self):
        parts = [p for p in [self.num, self.street, self.ward, self.district, self.city] if p]
        return ", ".join(parts)

    def get_full_address(self):
        return str(self)
