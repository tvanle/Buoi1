from .models import Customer, Address
from cart.models import Cart


class CustomerDAO:
    """Data Access Object cho Customer"""

    @staticmethod
    def register(id, name, email, password, address=None):
        """Đăng ký khách hàng mới"""
        customer = Customer.objects.create(
            id=id,
            name=name,
            email=email,
            password=password,
            address=address
        )
        # Tạo giỏ hàng cho khách hàng mới
        Cart.objects.create(customer=customer)
        return customer

    @staticmethod
    def view_cart(customer_id):
        """Xem giỏ hàng của khách hàng"""
        try:
            customer = Customer.objects.get(id=customer_id)
            cart = customer.cart
            return cart.items.all()
        except Customer.DoesNotExist:
            return None

    @staticmethod
    def get_by_id(customer_id):
        """Lấy khách hàng theo ID"""
        try:
            return Customer.objects.get(id=customer_id)
        except Customer.DoesNotExist:
            return None

    @staticmethod
    def get_all():
        """Lấy tất cả khách hàng"""
        return Customer.objects.all()

    @staticmethod
    def delete(customer_id):
        """Xóa khách hàng"""
        try:
            customer = Customer.objects.get(id=customer_id)
            customer.delete()
            return True
        except Customer.DoesNotExist:
            return False
