from django.urls import path
from . import views

urlpatterns = [
    path("", views.ListRegisterUserAPView.as_view()),
    path("<int:pk>/", views.UserDetailAPIView.as_view()),
    path("me/", views.WhoIAmAPIView.as_view())
]