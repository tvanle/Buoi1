from .models import Cart, CartItem
from customer.models import Customer
from book.models import Book


class OrderDAO:
    """Data Access Object cho Order/Cart"""

    @staticmethod
    def get_cart_by_customer(customer_id):
        """Lấy giỏ hàng theo khách hàng"""
        try:
            customer = Customer.objects.get(id=customer_id)
            return customer.cart
        except Customer.DoesNotExist:
            return None

    @staticmethod
    def add_item_to_cart(customer_id, book_id, quantity=1):
        """Thêm sách vào giỏ hàng"""
        try:
            customer = Customer.objects.get(id=customer_id)
            book = Book.objects.get(id=book_id)
            cart = customer.cart
            return cart.add_to_cart(book, quantity)
        except (Customer.DoesNotExist, Book.DoesNotExist):
            return None

    @staticmethod
    def remove_item_from_cart(customer_id, book_id):
        """Xóa sách khỏi giỏ hàng"""
        try:
            customer = Customer.objects.get(id=customer_id)
            cart = customer.cart
            cart_item = CartItem.objects.get(cart=cart, book_id=book_id)
            cart_item.delete()
            return True
        except (Customer.DoesNotExist, CartItem.DoesNotExist):
            return False

    @staticmethod
    def update_item_quantity(customer_id, book_id, quantity):
        """Cập nhật số lượng sách trong giỏ hàng"""
        try:
            customer = Customer.objects.get(id=customer_id)
            cart = customer.cart
            cart_item = CartItem.objects.get(cart=cart, book_id=book_id)
            cart_item.quantity = quantity
            cart_item.save()
            return cart_item
        except (Customer.DoesNotExist, CartItem.DoesNotExist):
            return None

    @staticmethod
    def get_cart_items(customer_id):
        """Lấy tất cả items trong giỏ hàng"""
        try:
            customer = Customer.objects.get(id=customer_id)
            return customer.cart.items.all()
        except Customer.DoesNotExist:
            return None

    @staticmethod
    def clear_cart(customer_id):
        """Xóa tất cả items trong giỏ hàng"""
        try:
            customer = Customer.objects.get(id=customer_id)
            customer.cart.items.all().delete()
            return True
        except Customer.DoesNotExist:
            return False
