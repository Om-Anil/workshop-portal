from django.urls import path
from .views import (ProfileView, SignupView, WorkshopCreateView, WorkshopDeleteView,
                    WorkshopDetailView, WorkshopListView, WorkshopUpdateView)

urlpatterns = [
    path("", WorkshopListView.as_view(), name="workshop-list"),
    path("signup/", SignupView.as_view(), name="signup"),
    path("profile/", ProfileView.as_view(), name="profile"),
    path("workshops/new/", WorkshopCreateView.as_view(), name="workshop-create"),
    path("workshops/<int:pk>/", WorkshopDetailView.as_view(), name="workshop-detail"),
    path("workshops/<int:pk>/edit/", WorkshopUpdateView.as_view(), name="workshop-update"),
    path("workshops/<int:pk>/delete/", WorkshopDeleteView.as_view(), name="workshop-delete"),
]
