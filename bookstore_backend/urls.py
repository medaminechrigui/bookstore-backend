"""
URL configuration for bookstore_backend project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
]

# Configuration pour servir les fichiers media en développement
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Personnalisation de l'interface admin
admin.site.site_header = "Administration Boutique de Livres"
admin.site.site_title = "Admin Bookstore"
admin.site.index_title = "Gestion de la boutique"
