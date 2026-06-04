from django.urls import path
from . import views

urlpatterns = [
    path("", views.AIAdviceAPIView.as_view()),
]