from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    """Configuration de l'interface admin pour le modèle Book"""

    list_display = ['titre', 'auteur', 'prix', 'stock', 'is_available', 'created_at']
    list_filter = ['langue', 'editeur', 'created_at']
    search_fields = ['titre', 'auteur', 'isbn', 'editeur']
    ordering = ['-created_at']

    fieldsets = (
        ('Informations principales', {
            'fields': ('titre', 'auteur', 'description', 'couverture')
        }),
        ('Détails du livre', {
            'fields': ('isbn', 'nombre_pages', 'langue', 'editeur', 'date_publication')
        }),
        ('Prix et stock', {
            'fields': ('prix', 'stock')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    readonly_fields = ['created_at', 'updated_at']

    def is_available(self, obj):
        """Affiche si le livre est disponible"""
        return obj.is_available
    is_available.boolean = True
    is_available.short_description = 'Disponible'