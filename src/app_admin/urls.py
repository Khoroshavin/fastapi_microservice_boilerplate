from django.conf.urls.i18n import i18n_patterns
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

from app_admin.base.views import health_check
from app_admin import settings


urlpatterns = [
    path(
        '/',
        include(
            [
                path('healthcheck/', health_check),
            ]
        ),
    ),
    path('i18n/', include('django.conf.urls.i18n')),
]

if settings.IS_DEVELOPMENT:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


urlpatterns += i18n_patterns(path('', admin.site.urls))
