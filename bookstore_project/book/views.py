from django.shortcuts import render, get_object_or_404
from .models import Book, Category


def home(request):
    """Trang chủ"""
    books = Book.objects.all().order_by('-id')[:8]
    return render(request, 'home.html', {'books': books})


def book_list(request):
    """Danh sách sách"""
    books = Book.objects.all()
    categories = Category.objects.all()

    # Lọc theo thể loại
    category_id = request.GET.get('category')
    selected_category = None
    if category_id:
        selected_category = int(category_id)
        books = books.filter(category_id=category_id)

    return render(request, 'book_list.html', {
        'books': books,
        'categories': categories,
        'selected_category': selected_category
    })


def book_detail(request, book_id):
    """Chi tiết sách"""
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'book_detail.html', {'book': book})
