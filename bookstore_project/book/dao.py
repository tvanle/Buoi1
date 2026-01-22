from .models import Book, Category


class BookDAO:
    """Data Access Object cho Book"""

    @staticmethod
    def update_book(book_id, title=None, author=None, stock=None, price=None):
        """Cập nhật thông tin sách"""
        try:
            book = Book.objects.get(id=book_id)
            if title:
                book.title = title
            if author:
                book.author = author
            if stock is not None:
                book.stock = stock
            if price is not None:
                book.price = price
            book.save()
            return book
        except Book.DoesNotExist:
            return None

    @staticmethod
    def create(title, author, stock=0, price=0.0, category=None):
        """Tạo sách mới"""
        return Book.objects.create(
            title=title,
            author=author,
            stock=stock,
            price=price,
            category=category
        )

    @staticmethod
    def get_by_id(book_id):
        """Lấy sách theo ID"""
        try:
            return Book.objects.get(id=book_id)
        except Book.DoesNotExist:
            return None

    @staticmethod
    def get_all():
        """Lấy tất cả sách"""
        return Book.objects.all()

    @staticmethod
    def get_by_category(category_id):
        """Lấy sách theo thể loại"""
        return Book.objects.filter(category_id=category_id)

    @staticmethod
    def delete(book_id):
        """Xóa sách"""
        try:
            book = Book.objects.get(id=book_id)
            book.delete()
            return True
        except Book.DoesNotExist:
            return False
