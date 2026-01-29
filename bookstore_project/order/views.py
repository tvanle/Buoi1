from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Order
from .dao import OrderDAO
from customer.models import Customer, Address
from cart.dao import OrderDAO as CartDAO


def checkout(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        messages.warning(request, 'Vui long dang nhap!')
        return redirect('login')

    customer = Customer.objects.get(id=customer_id)
    addresses = customer.addresses.all()
    cart_items = customer.cart.items.all()

    if not cart_items.exists():
        messages.warning(request, 'Gio hang trong!')
        return redirect('cart_view')

    total = sum(item.book.price * item.quantity for item in cart_items)
    for item in cart_items:
        item.subtotal = item.book.price * item.quantity

    if request.method == 'POST':
        address_id = request.POST.get('address_id')
        payment_method = request.POST.get('payment_method', 'cod')
        shipping_method = request.POST.get('shipping_method', 'standard')
        note = request.POST.get('note', '')

        if not address_id:
            messages.error(request, 'Vui long chon dia chi giao hang!')
            return render(request, 'order/checkout.html', {
                'cart_items': cart_items, 'total': total,
                'addresses': addresses,
            })

        order = OrderDAO.create_from_cart(customer_id, address_id, payment_method, shipping_method, note)
        if order:
            messages.success(request, f'Dat hang thanh cong! Ma don: #{order.id}')
            return redirect('order_detail', order_id=order.id)
        else:
            messages.error(request, 'Dat hang that bai!')

    return render(request, 'order/checkout.html', {
        'cart_items': cart_items,
        'total': total,
        'addresses': addresses,
    })


def order_list(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')
    orders = OrderDAO.get_by_customer(customer_id)
    return render(request, 'order/order_list.html', {'orders': orders})


def order_detail(request, order_id):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')
    order = get_object_or_404(Order, id=order_id, customer_id=customer_id)
    return render(request, 'order/order_detail.html', {'order': order})


def cancel_order(request, order_id):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')
    if OrderDAO.cancel_order(order_id):
        messages.success(request, 'Da huy don hang!')
    else:
        messages.error(request, 'Khong the huy don hang nay!')
    return redirect('order_detail', order_id=order_id)
