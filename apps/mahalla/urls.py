from django.urls import path
from . import views

urlpatterns = [
    path("", views.MahallaListCreateView.as_view()),
    path("<int:pk>/", views.MahallaDetailView.as_view()),
]