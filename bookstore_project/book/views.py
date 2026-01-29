from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Book, Category, Author
from .dao import BookDAO


def home(request):
    books = Book.objects.filter(is_active=True).order_by('-id')[:8]
    categories = Category.objects.all()
    return render(request, 'home.html', {'books': books, 'categories': categories})


def book_list(request):
    categories = Category.objects.all()
    category_id = request.GET.get('category')
    keyword = request.GET.get('q', '')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')

    books = BookDAO.filter_books(
        category_id=category_id, min_price=min_price,
        max_price=max_price, keyword=keyword if keyword else None
    )

    paginator = Paginator(books, 9)
    page_obj = paginator.get_page(request.GET.get('page'))
    selected_category = int(category_id) if category_id else None

    return render(request, 'book_list.html', {
        'page_obj': page_obj, 'categories': categories,
        'selected_category': selected_category, 'keyword': keyword,
        'min_price': min_price or '', 'max_price': max_price or '',
    })


def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    related_books = Book.objects.filter(category=book.category, is_active=True).exclude(id=book.id)[:4]

    reviews = []
    avg_score = 0
    try:
        from review.dao import ReviewDAO
        reviews = ReviewDAO.get_by_book(book_id)
        avg_score = ReviewDAO.get_average_score(book_id)
    except Exception:
        pass

    is_in_wishlist = False
    customer_id = request.session.get('customer_id')
    if customer_id:
        try:
            from wishlist.dao import WishlistDAO
            is_in_wishlist = WishlistDAO.is_in_wishlist(customer_id, book_id)
        except Exception:
            pass

    return render(request, 'book_detail.html', {
        'book': book, 'related_books': related_books,
        'reviews': reviews, 'avg_score': avg_score,
        'is_in_wishlist': is_in_wishlist,
    })


def book_search(request):
    keyword = request.GET.get('q', '')
    books = BookDAO.search(keyword) if keyword else Book.objects.none()
    paginator = Paginator(books, 9)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'book_search.html', {'page_obj': page_obj, 'keyword': keyword})
