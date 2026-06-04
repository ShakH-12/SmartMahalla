from django.urls import path
from . import views

urlpatterns = [
    path("", views.PopStatsAPIView.as_view()),
    path("more/", views.ByMahallaPopStatsAPIView.as_view()),
]