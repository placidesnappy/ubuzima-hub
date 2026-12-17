"""
URL configuration for ubuzima_project project.
"""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # Language switcher (POST to /i18n/setlang/)
    path('i18n/', include('django.conf.urls.i18n')),
    path('admin/', admin.site.urls),
    path('', include('ubuzima.urls')),
]
