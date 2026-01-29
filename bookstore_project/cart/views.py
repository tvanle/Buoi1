from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Cart, CartItem
from .dao import OrderDAO
from customer.models import Customer
from book.models import Book


def cart_view(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        messages.warning(request, 'Vui long dang nhap de xem gio hang!')
        return redirect('login')

    cart_items = OrderDAO.get_cart_items(customer_id)
    total = 0
    if cart_items:
        for item in cart_items:
            item.subtotal = item.book.price * item.quantity
            total += item.subtotal

    return render(request, 'cart.html', {'cart_items': cart_items, 'total': total})


def add_to_cart(request, book_id):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        messages.warning(request, 'Vui long dang nhap!')
        return redirect('login')

    quantity = int(request.POST.get('quantity', 1))
    book = get_object_or_404(Book, id=book_id)
    if book.stock < quantity:
        messages.error(request, 'So luong sach trong kho khong du!')
        return redirect('book_detail', book_id=book_id)

    OrderDAO.add_item_to_cart(customer_id, book_id, quantity)
    messages.success(request, f'Da them "{book.title}" vao gio hang!')
    return redirect('cart_view')


def update_cart(request, item_id):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')

    quantity = int(request.POST.get('quantity', 1))
    cart_item = get_object_or_404(CartItem, id=item_id)
    if quantity > cart_item.book.stock:
        messages.error(request, 'So luong vuot qua ton kho!')
    else:
        cart_item.quantity = quantity
        cart_item.save()
        messages.success(request, 'Da cap nhat gio hang!')
    return redirect('cart_view')


def remove_from_cart(request, item_id):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')

    cart_item = get_object_or_404(CartItem, id=item_id)
    book_title = cart_item.book.title
    cart_item.delete()
    messages.success(request, f'Da xoa "{book_title}" khoi gio hang!')
    return redirect('cart_view')


def clear_cart(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')

    OrderDAO.clear_cart(customer_id)
    messages.success(request, 'Da xoa tat ca sach trong gio hang!')
    return redirect('cart_view')
