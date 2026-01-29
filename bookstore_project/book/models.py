from django.db import models


class Author(models.Model):
    """Tac gia"""
    name = models.CharField(max_length=255, verbose_name="Ten tac gia")
    address = models.CharField(max_length=255, blank=True, null=True, verbose_name="Dia chi")
    date_of_birth = models.DateField(blank=True, null=True, verbose_name="Ngay sinh")
    email = models.EmailField(blank=True, null=True, verbose_name="Email")
    description = models.TextField(blank=True, null=True, verbose_name="Tieu su")
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="SDT")

    class Meta:
        verbose_name = "Tac gia"
        verbose_name_plural = "Tac gia"

    def __str__(self):
        return self.name


class Publisher(models.Model):
    """Nha xuat ban"""
    name = models.CharField(max_length=255, verbose_name="Ten NXB")
    address = models.CharField(max_length=500, blank=True, null=True, verbose_name="Dia chi")
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="SDT")
    email = models.EmailField(blank=True, null=True, verbose_name="Email")

    class Meta:
        verbose_name = "Nha xuat ban"
        verbose_name_plural = "Nha xuat ban"

    def __str__(self):
        return self.name


class Category(models.Model):
    """The loai sach"""
    type = models.CharField(max_length=100, verbose_name="Loai")
    description = models.CharField(max_length=500, blank=True, null=True, verbose_name="Mo ta")

    class Meta:
        verbose_name = "The loai"
        verbose_name_plural = "The loai"

    def __str__(self):
        return self.type


class Book(models.Model):
    """Sach"""
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=255, verbose_name="Tieu de")
    author = models.ForeignKey(
        Author,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='books',
        verbose_name="Tac gia"
    )
    publisher = models.ForeignKey(
        Publisher,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='books',
        verbose_name="NXB"
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='books',
        verbose_name="The loai"
    )
    price = models.FloatField(default=0.0, verbose_name="Gia")
    stock = models.IntegerField(default=0, verbose_name="So luong ton")
    description = models.TextField(blank=True, null=True, verbose_name="Mo ta")
    publish_year = models.IntegerField(blank=True, null=True, verbose_name="Nam xuat ban")
    image = models.ImageField(upload_to='books/', blank=True, null=True, verbose_name="Anh bia")
    is_active = models.BooleanField(default=True, verbose_name="Hoat dong")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngay tao")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Ngay cap nhat")

    class Meta:
        verbose_name = "Sach"
        verbose_name_plural = "Sach"

    def __str__(self):
        return self.title

    def update_book(self, **kwargs):
        for key, value in kwargs.items():
            if hasattr(self, key) and value is not None:
                setattr(self, key, value)
        self.save()

    def reduce_stock(self, qty):
        if self.stock >= qty:
            self.stock -= qty
            self.save()
            return True
        return False

    def increase_stock(self, qty):
        self.stock += qty
        self.save()

    def is_in_stock(self):
        return self.stock > 0
