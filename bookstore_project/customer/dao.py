from .models import Customer, Address
from cart.models import Cart
from wishlist.models import Wishlist
from django.contrib.auth.hashers import make_password, check_password


class CustomerDAO:
    @staticmethod
    def register(id, name, email, password, phone=None):
        customer = Customer.objects.create(
            id=id, name=name, email=email,
            password=make_password(password),
            phone=phone,
        )
        Cart.objects.create(customer=customer)
        Wishlist.objects.create(customer=customer)
        return customer

    @staticmethod
    def login(email, password):
        try:
            customer = Customer.objects.get(email=email)
            if check_password(password, customer.password):
                return customer
            return None
        except Customer.DoesNotExist:
            return None

    @staticmethod
    def get_by_id(customer_id):
        try:
            return Customer.objects.get(id=customer_id)
        except Customer.DoesNotExist:
            return None

    @staticmethod
    def get_all():
        return Customer.objects.all()

    @staticmethod
    def update_profile(customer_id, **kwargs):
        try:
            customer = Customer.objects.get(id=customer_id)
            for key, value in kwargs.items():
                if hasattr(customer, key) and value:
                    setattr(customer, key, value)
            customer.save()
            return customer
        except Customer.DoesNotExist:
            return None

    @staticmethod
    def add_address(customer_id, num='', street='', ward='', district='', city='', is_default=False):
        if is_default:
            Address.objects.filter(customer_id=customer_id).update(is_default=False)
        return Address.objects.create(
            customer_id=customer_id, num=num, street=street,
            ward=ward, district=district, city=city, is_default=is_default,
        )

    @staticmethod
    def get_addresses(customer_id):
        return Address.objects.filter(customer_id=customer_id)

    @staticmethod
    def delete(customer_id):
        try:
            Customer.objects.get(id=customer_id).delete()
            return True
        except Customer.DoesNotExist:
            return False
