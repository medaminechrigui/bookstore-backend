from django.db import models
from django.contrib.auth import get_user_model
User = get_user_model()
class Book(models.Model):
    """Modèle pour les livres"""
    
    titre = models.CharField(max_length=200, verbose_name="Titre")
    auteur = models.CharField(max_length=200, verbose_name="Auteur")
    description = models.TextField(blank=True, null=True, verbose_name="Description")
    prix = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Prix")
    couverture = models.ImageField(
        upload_to='books/covers/',
        blank=True,
        null=True,
        verbose_name="Couverture"
    )
    isbn = models.CharField(
        max_length=13,
        blank=True,
        null=True,
        unique=True,
        verbose_name="ISBN"
    )
    nombre_pages = models.IntegerField(blank=True, null=True, verbose_name="Nombre de pages")
    langue = models.CharField(max_length=50, default='Français', verbose_name="Langue")
    editeur = models.CharField(max_length=200, blank=True, null=True, verbose_name="Éditeur")
    date_publication = models.DateField(blank=True, null=True, verbose_name="Date de publication")
    stock = models.IntegerField(default=0, verbose_name="Stock disponible")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date d'ajout")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Dernière modification")

    class Meta:
        verbose_name = "Livre"
        verbose_name_plural = "Livres"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.titre} - {self.auteur}"

    @property
    def is_available(self):
        """Vérifie si le livre est disponible"""
        return self.stock > 0
class Panier(models.Model):
    """Modèle pour le panier d'achat"""
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE, 
        related_name='panier',
        verbose_name="Utilisateur"
    )
    items = models.JSONField(
        default=list,
        verbose_name="Articles",
        help_text="Format: [{book_id: 1, quantity: 2, prix_unitaire: 15.99}]"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Dernière modification")
    
    class Meta:
        verbose_name = "Panier"
        verbose_name_plural = "Paniers"
    
    def __str__(self):
        return f"Panier de {self.user.username}"
    
    def calculate_total(self):
        """Calculer le total du panier"""
        total = 0
        for item in self.items:
            total += float(item['prix_unitaire']) * item['quantity']
        return round(total, 2)
    
    def item_count(self):
        """Nombre total d'articles"""
        return sum(item['quantity'] for item in self.items)


class Commande(models.Model):
    """Modèle pour les commandes"""
    STATUS_CHOICES = [
        ('en_attente', 'En attente'),
        ('confirmee', 'Confirmée'),
        ('en_preparation', 'En préparation'),
        ('expedie', 'Expédiée'),
        ('livree', 'Livrée'),
        ('annulee', 'Annulée'),
    ]
    
    user = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name='commandes',
        verbose_name="Client"
    )
    numero_commande = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Numéro de commande"
    )
    items = models.JSONField(
        verbose_name="Articles commandés",
        help_text="Copie des articles au moment de la commande"
    )
    total = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Total"
    )
    statut = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='en_attente',
        verbose_name="Statut"
    )
    adresse_livraison = models.TextField(verbose_name="Adresse de livraison")
    notes = models.TextField(blank=True, null=True, verbose_name="Notes")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de commande")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Dernière modification")
    
    class Meta:
        verbose_name = "Commande"
        verbose_name_plural = "Commandes"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.numero_commande} - {self.user.username}"
    
    def save(self, *args, **kwargs):
        """Générer le numéro de commande automatiquement"""
        if not self.numero_commande:
            from datetime import datetime
            date_str = datetime.now().strftime('%Y%m%d')
            # Compter les commandes du jour
            count = Commande.objects.filter(
                numero_commande__startswith=f'CMD-{date_str}'
            ).count() + 1
            self.numero_commande = f'CMD-{date_str}-{count:03d}'
        super().save(*args, **kwargs)