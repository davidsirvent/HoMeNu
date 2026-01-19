from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('accounts/', include('accounts.urls')),
    path('admin/', admin.site.urls),
    path("__reload__/", include("django_browser_reload.urls")),
    path('tinymce/', include('tinymce.urls')),
    path('', include('core.urls')),
    path('recetas/', include('recetas.urls')),
    path('calendario/', include('calendario.urls')),
]
