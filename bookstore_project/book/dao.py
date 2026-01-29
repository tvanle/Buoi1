from .models import Book, Category, Author, Publisher
from django.db.models import Q


class BookDAO:
    @staticmethod
    def create(title, author=None, publisher=None, stock=0, price=0.0, category=None, **kwargs):
        return Book.objects.create(
            title=title, author=author, publisher=publisher,
            stock=stock, price=price, category=category, **kwargs
        )

    @staticmethod
    def get_by_id(book_id):
        try:
            return Book.objects.get(id=book_id)
        except Book.DoesNotExist:
            return None

    @staticmethod
    def get_all():
        return Book.objects.filter(is_active=True)

    @staticmethod
    def get_by_category(category_id):
        return Book.objects.filter(category_id=category_id, is_active=True)

    @staticmethod
    def get_by_author(author_id):
        return Book.objects.filter(author_id=author_id, is_active=True)

    @staticmethod
    def search(keyword):
        return Book.objects.filter(
            Q(title__icontains=keyword) |
            Q(author__name__icontains=keyword) |
            Q(description__icontains=keyword),
            is_active=True
        )

    @staticmethod
    def filter_books(category_id=None, min_price=None, max_price=None, keyword=None):
        qs = Book.objects.filter(is_active=True)
        if category_id:
            qs = qs.filter(category_id=category_id)
        if min_price:
            qs = qs.filter(price__gte=min_price)
        if max_price:
            qs = qs.filter(price__lte=max_price)
        if keyword:
            qs = qs.filter(Q(title__icontains=keyword) | Q(author__name__icontains=keyword))
        return qs

    @staticmethod
    def update_book(book_id, **kwargs):
        try:
            book = Book.objects.get(id=book_id)
            book.update_book(**kwargs)
            return book
        except Book.DoesNotExist:
            return None

    @staticmethod
    def delete(book_id):
        try:
            book = Book.objects.get(id=book_id)
            book.delete()
            return True
        except Book.DoesNotExist:
            return False
