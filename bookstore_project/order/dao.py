from .models import Order, BookOrdered, Payment, Shipping
from customer.models import Customer, Address
from cart.models import Cart
from django.utils import timezone


class OrderDAO:
    @staticmethod
    def create_from_cart(customer_id, address_id, payment_method='cod', shipping_method='standard', note=''):
        customer = Customer.objects.get(id=customer_id)
        address = Address.objects.get(id=address_id)
        cart = customer.cart
        cart_items = cart.items.all()

        if not cart_items.exists():
            return None

        shipping_fee = Shipping.SHIPPING_FEES.get(shipping_method, 30000)
        order = Order.objects.create(
            customer=customer,
            shipping_address=address,
            shipping_fee=shipping_fee,
            note=note,
        )

        total = 0
        for item in cart_items:
            BookOrdered.objects.create(
                order=order,
                book=item.book,
                quantity=item.quantity,
                price=item.book.price,
            )
            item.book.reduce_stock(item.quantity)
            total += item.book.price * item.quantity

        order.total_price = total
        order.final_price = total + shipping_fee
        order.save()

        Payment.objects.create(
            order=order,
            method_name=payment_method,
            amount=order.final_price,
        )
        Shipping.objects.create(
            order=order,
            method_name=shipping_method,
            fee=shipping_fee,
        )

        cart_items.delete()
        return order

    @staticmethod
    def get_by_id(order_id):
        try:
            return Order.objects.get(id=order_id)
        except Order.DoesNotExist:
            return None

    @staticmethod
    def get_by_customer(customer_id):
        return Order.objects.filter(customer_id=customer_id)

    @staticmethod
    def update_status(order_id, status):
        try:
            order = Order.objects.get(id=order_id)
            order.status = status
            order.save()
            return order
        except Order.DoesNotExist:
            return None

    @staticmethod
    def cancel_order(order_id):
        try:
            order = Order.objects.get(id=order_id)
            return order.cancel_order()
        except Order.DoesNotExist:
            return False

    @staticmethod
    def apply_discount(order_id, discount_code):
        from promotion.models import DiscountCode
        try:
            order = Order.objects.get(id=order_id)
            code = DiscountCode.objects.get(code=discount_code)
            if code.is_valid():
                discount = code.apply(order.total_price)
                order.discount_amount = discount
                order.final_price = order.total_price - discount + order.shipping_fee
                order.save()
                code.use()
                return discount
            return 0
        except (Order.DoesNotExist, DiscountCode.DoesNotExist):
            return 0
