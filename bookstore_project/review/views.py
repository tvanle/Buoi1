from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages
from .dao import ReviewDAO
from book.models import Book


def add_review(request, book_id):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        messages.warning(request, 'Vui long dang nhap de danh gia!')
        return redirect('login')

    if request.method == 'POST':
        score = float(request.POST.get('score', 5))
        comment = request.POST.get('comment', '')
        ReviewDAO.create(customer_id, book_id, score, comment)
        messages.success(request, 'Da gui danh gia!')

    return redirect('book_detail', book_id=book_id)
