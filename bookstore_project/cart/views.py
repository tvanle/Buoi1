from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Cart, CartItem
from .dao import OrderDAO
from customer.models import Customer
from book.models import Book


def cart_view(request):
    """Xem giỏ hàng"""
    customer_id = request.session.get('customer_id')
    if not customer_id:
        messages.warning(request, 'Vui lòng đăng nhập để xem giỏ hàng!')
        return redirect('login')

    cart_items = OrderDAO.get_cart_items(customer_id)

    # Tính subtotal cho mỗi item
    total = 0
    if cart_items:
        for item in cart_items:
            item.subtotal = item.book.price * item.quantity
            total += item.subtotal

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })


def add_to_cart(request, book_id):
    """Thêm sách vào giỏ hàng"""
    customer_id = request.session.get('customer_id')
    if not customer_id:
        messages.warning(request, 'Vui lòng đăng nhập để thêm sách vào giỏ hàng!')
        return redirect('login')

    quantity = int(request.POST.get('quantity', 1))
    book = get_object_or_404(Book, id=book_id)

    if book.stock < quantity:
        messages.error(request, 'Số lượng sách trong kho không đủ!')
        return redirect('book_detail', book_id=book_id)

    OrderDAO.add_item_to_cart(customer_id, book_id, quantity)
    messages.success(request, f'Đã thêm "{book.title}" vào giỏ hàng!')
    return redirect('cart_view')


def update_cart(request, item_id):
    """Cập nhật số lượng trong giỏ hàng"""
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')

    quantity = int(request.POST.get('quantity', 1))
    cart_item = get_object_or_404(CartItem, id=item_id)

    if quantity > cart_item.book.stock:
        messages.error(request, 'Số lượng vượt quá tồn kho!')
    else:
        cart_item.quantity = quantity
        cart_item.save()
        messages.success(request, 'Đã cập nhật giỏ hàng!')

    return redirect('cart_view')


def remove_from_cart(request, item_id):
    """Xóa sách khỏi giỏ hàng"""
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')

    cart_item = get_object_or_404(CartItem, id=item_id)
    book_title = cart_item.book.title
    cart_item.delete()
    messages.success(request, f'Đã xóa "{book_title}" khỏi giỏ hàng!')
    return redirect('cart_view')


def clear_cart(request):
    """Xóa tất cả sách trong giỏ hàng"""
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')

    OrderDAO.clear_cart(customer_id)
    messages.success(request, 'Đã xóa tất cả sách trong giỏ hàng!')
    return redirect('cart_view')
