"""
URL configuration for wheel project.
"""

from django.http import HttpResponse
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core.admin import custom_admin_site
from django.contrib.admin.sites import site


for model, model_admin in site._registry.items():
    try:
        custom_admin_site.register(model, model_admin.__class__)
    except admin.sites.AlreadyRegistered:
        pass


def test_site(request):
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Wheelluck Test</title>
    </head>
    <body>
        <h1>Test Site</h1>
        <p>This is a test page for Wheelluck widget.</p>

        <script src="http://127.0.0.1:8000/promotion/widget.js"
                type="text/javascript"
                id="wheelluck-script"
                defer="defer"></script>
    </body>
    </html>
    """
    return HttpResponse(html)


urlpatterns = [
    path('', include('home.urls')),
    path('admin/', custom_admin_site.urls),
    path('promotion/', include('promotion.urls')),
    path('help/', include('help.urls')),
    path('test/', test_site),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)