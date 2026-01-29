from django.shortcuts import render, redirect
from django.contrib import messages
from .dao import WishlistDAO


def wishlist_view(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')
    items = WishlistDAO.get_items(customer_id)
    return render(request, 'wishlist/wishlist.html', {'items': items})


def toggle_wishlist(request, book_id):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        messages.warning(request, 'Vui long dang nhap!')
        return redirect('login')

    if WishlistDAO.is_in_wishlist(customer_id, book_id):
        WishlistDAO.remove_item(customer_id, book_id)
        messages.success(request, 'Da xoa khoi danh sach yeu thich!')
    else:
        WishlistDAO.add_item(customer_id, book_id)
        messages.success(request, 'Da them vao danh sach yeu thich!')

    return redirect(request.META.get('HTTP_REFERER', 'book_list'))
