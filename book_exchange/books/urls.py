from django.urls import path

from .views import (
    BookCreateView, BookDeleteView, BookDetailView, BookListView, BookUpdateView,
    HomeView, PortalLoginView, PortalLogoutView, ProfileView, SignupView,
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('books/', BookListView.as_view(), name='book-list'),
    path('books/add/', BookCreateView.as_view(), name='book-create'),
    path('books/<int:pk>/', BookDetailView.as_view(), name='book-detail'),
    path('books/<int:pk>/edit/', BookUpdateView.as_view(), name='book-update'),
    path('books/<int:pk>/delete/', BookDeleteView.as_view(), name='book-delete'),
    path('accounts/signup/', SignupView.as_view(), name='signup'),
    path('accounts/login/', PortalLoginView.as_view(), name='login'),
    path('accounts/logout/', PortalLogoutView.as_view(), name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
]
