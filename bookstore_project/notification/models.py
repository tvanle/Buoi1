from django.db import models
from customer.models import Customer


class Notification(models.Model):
    TYPE_CHOICES = [
        ('order_status', 'Trang thai don hang'),
        ('promotion', 'Khuyen mai'),
        ('system', 'He thong'),
    ]

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='notifications', verbose_name="Khach hang")
    title = models.CharField(max_length=255, verbose_name="Tieu de")
    content = models.TextField(verbose_name="Noi dung")
    type = models.CharField(max_length=30, choices=TYPE_CHOICES, default='system', verbose_name="Loai")
    is_read = models.BooleanField(default=False, verbose_name="Da doc")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngay tao")

    class Meta:
        verbose_name = "Thong bao"
        verbose_name_plural = "Thong bao"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def mark_as_read(self):
        self.is_read = True
        self.save()
