# books/serializers.py
from rest_framework import serializers
from .models import Book, Panier, Commande
from django.contrib.auth import get_user_model

User = get_user_model()

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'


class PanierSerializer(serializers.ModelSerializer):
    # Optional: include item_count and total as read-only fields
    item_count = serializers.SerializerMethodField()
    total = serializers.SerializerMethodField()

    class Meta:
        model = Panier
        fields = ['id', 'user', 'items', 'created_at', 'updated_at', 'item_count', 'total']
        read_only_fields = ['user', 'created_at', 'updated_at', 'item_count', 'total']

    def get_item_count(self, obj):
        return obj.item_count()

    def get_total(self, obj):
        return obj.calculate_total()


class CommandeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Commande
        fields = '__all__'
        read_only_fields = ['numero_commande', 'user', 'created_at', 'updated_at']
