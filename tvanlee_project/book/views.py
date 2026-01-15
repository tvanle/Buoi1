from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Book


def book_list(request):
    books = Book.objects.all()
    return render(request, 'book/book_list.html', {'books': books})


def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'book/book_detail.html', {'book': book})
