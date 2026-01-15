from django.db import models
import uuid


class Customer(models.Model):
    id = models.CharField(max_length=50, unique=True, default=uuid.uuid4, editable=False)
    userName = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=255)
    phoneNumber = models.CharField(max_length=20, blank=True, null=True)
    dob = models.DateField(blank=True, null=True, verbose_name="Date of Birth")

    class Meta:
        db_table = 'customer'
        verbose_name = 'Customer'
        verbose_name_plural = 'Customers'

    def __str__(self):
        return self.userName
