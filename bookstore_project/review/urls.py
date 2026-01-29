from django.urls import path
from . import views

urlpatterns = [
    path('books/<int:book_id>/review/', views.add_review, name='add_review'),
]
