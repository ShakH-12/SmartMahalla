from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# handler404 = 'apps.user.views.custom_404'

urlpatterns = [
    path("", include("apps.web.urls")),
    path("admin/", admin.site.urls),
    path("api/user/", include("apps.user.urls")),
    path("api/land/", include("apps.land.urls")),
    path("api/mahalla/", include("apps.mahalla.urls")),
    path("api/rayon/", include("apps.rayon.urls")),
    path("api/analysis/", include("apps.analysis.urls")),
    path("api/ai/", include("apps.ai.urls")),

    path("api/token/", TokenObtainPairView.as_view()),
    path("api/refresh/", TokenRefreshView.as_view()),
]

urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)