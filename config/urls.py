"""
URL configuration for MAARK Institute project.
"""
import os
from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from django.views.static import serve
from django.shortcuts import render

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.core.urls')),
]


# Custom error handlers (used by Django when no matching handler is in the
# root URLconf). Rendered even when DEBUG=False.

def handler404(request, exception=None):
    """Render the custom 404 page with a proper 404 status code."""
    return render(request, '404.html', status=404)

def handler500(request):
    """Render the custom 500 page with a proper 500 status code."""
    return render(request, '500.html', status=500)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

if not settings.DEBUG and not os.environ.get('CLOUDINARY_URL') and os.environ.get('SERVE_MEDIA_LOCALLY', 'False').lower() == 'true':
    urlpatterns += [
        re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
    ]
