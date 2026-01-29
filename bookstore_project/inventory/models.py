from django.db import models
from book.models import Book


class Supplier(models.Model):
    name = models.CharField(max_length=255, verbose_name="Ten NCC")
    email = models.EmailField(blank=True, null=True, verbose_name="Email")
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="SDT")
    address = models.CharField(max_length=500, blank=True, null=True, verbose_name="Dia chi")
    is_active = models.BooleanField(default=True, verbose_name="Hoat dong")

    class Meta:
        verbose_name = "Nha cung cap"
        verbose_name_plural = "Nha cung cap"

    def __str__(self):
        return self.name


class InventoryStaff(models.Model):
    name = models.CharField(max_length=255, verbose_name="Ho ten")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="SDT")
    address = models.CharField(max_length=255, blank=True, null=True, verbose_name="Dia chi")
    is_active = models.BooleanField(default=True, verbose_name="Hoat dong")
    hired_date = models.DateField(blank=True, null=True, verbose_name="Ngay vao lam")

    class Meta:
        verbose_name = "Nhan vien kho"
        verbose_name_plural = "Nhan vien kho"

    def __str__(self):
        return self.name


class Invoice(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Nhap'),
        ('confirmed', 'Da xac nhan'),
        ('received', 'Da nhan hang'),
        ('cancelled', 'Da huy'),
    ]

    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, related_name='invoices', verbose_name="NCC")
    inventory_staff = models.ForeignKey(InventoryStaff, on_delete=models.SET_NULL, null=True, related_name='invoices', verbose_name="NV kho")
    payment_date = models.DateField(blank=True, null=True, verbose_name="Ngay TT")
    total_price = models.FloatField(default=0, verbose_name="Tong tien")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft', verbose_name="Trang thai")
    note = models.TextField(blank=True, null=True, verbose_name="Ghi chu")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngay tao")

    class Meta:
        verbose_name = "Hoa don nhap"
        verbose_name_plural = "Hoa don nhap"

    def __str__(self):
        return f"HD-{self.id} ({self.supplier.name})"

    def calculate_total(self):
        total = sum(item.get_subtotal() for item in self.items.all())
        self.total_price = total
        self.save()
        return total


class BookInvoice(models.Model):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name='items', verbose_name="Hoa don")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='invoice_items', verbose_name="Sach")
    quantity = models.IntegerField(default=0, verbose_name="So luong nhap")
    price = models.FloatField(default=0, verbose_name="Gia nhap")

    class Meta:
        verbose_name = "Chi tiet hoa don nhap"
        verbose_name_plural = "Chi tiet hoa don nhap"

    def __str__(self):
        return f"{self.book.title} x {self.quantity}"

    def get_subtotal(self):
        return self.price * self.quantity
