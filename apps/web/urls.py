from django.urls import path
from . import views

urlpatterns = [
    path("", views.index),
    path("auth/", views.auth),
    path("map/", views.map),
    path("add_coordinates/", views.add_coordinates),
]