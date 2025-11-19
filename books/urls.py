# books/urls.py
from django.urls import path
from .views_cart import (
    BookListView, BookDetailView,
    PanierView, CommandeCreateView, CommandeListView
)

urlpatterns = [
    # Books
    path('books/', BookListView.as_view(), name='book-list'),
    path('books/<int:id>/', BookDetailView.as_view(), name='book-detail'),

    # Cart (panier)
    path('panier/', PanierView.as_view(), name='panier'),

    # Orders (commandes)
    path('commandes/', CommandeListView.as_view(), name='commande-list'),
    path('commandes/create/', CommandeCreateView.as_view(), name='commande-create'),
]
