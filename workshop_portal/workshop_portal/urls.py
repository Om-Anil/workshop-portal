from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from workshops.views import PortalLoginView, PortalLogoutView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("workshops.urls")),
    path("accounts/login/", PortalLoginView.as_view(), name="login"),
    path("accounts/logout/", PortalLogoutView.as_view(), name="logout"),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
