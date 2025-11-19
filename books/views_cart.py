# books/views_cart.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions, generics
from django.shortcuts import get_object_or_404
from decimal import Decimal

from .models import Book, Panier, Commande
from .serializers import BookSerializer, PanierSerializer, CommandeSerializer

class BookListView(generics.ListAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BookDetailView(generics.RetrieveAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    lookup_field = 'id'


class PanierView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        panier, _ = Panier.objects.get_or_create(user=request.user)
        serializer = PanierSerializer(panier)
        return Response(serializer.data)

    def post(self, request):
        """
        Add an item to the cart.
        Expected body: { "book_id": 1, "quantity": 2 }
        """
        book_id = request.data.get('book_id')
        quantity = int(request.data.get('quantity', 1))

        if not book_id:
            return Response({"error": "book_id is required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            book = Book.objects.get(pk=book_id)
        except Book.DoesNotExist:
            return Response({"error": "Book not found"}, status=status.HTTP_404_NOT_FOUND)

        panier, _ = Panier.objects.get_or_create(user=request.user)
        book_id_int = int(book_id)

        for item in panier.items:
            if int(item.get('book_id')) == book_id_int:
                item['quantity'] = int(item.get('quantity', 0)) + quantity
                panier.save()
                serializer = PanierSerializer(panier)
                return Response(serializer.data)

        panier.items.append({
            'book_id': book_id_int,
            'quantity': quantity,
            'prix_unitaire': str(book.price) if hasattr(book, 'price') else "0.00"
        })
        panier.save()
        serializer = PanierSerializer(panier)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def put(self, request):
        """
        Update quantity for an item.
        Expected body: { "book_id": 1, "quantity": 3 }
        """
        book_id = request.data.get('book_id')
        quantity = int(request.data.get('quantity', 0))

        if book_id is None:
            return Response({"error": "book_id is required"}, status=status.HTTP_400_BAD_REQUEST)

        panier, _ = Panier.objects.get_or_create(user=request.user)
        updated = False
        for item in panier.items:
            if int(item.get('book_id')) == int(book_id):
                if quantity <= 0:
                    # remove item
                    panier.items = [i for i in panier.items if int(i.get('book_id')) != int(book_id)]
                else:
                    item['quantity'] = quantity
                updated = True
                break

        if not updated:
            return Response({"error": "Item not found in panier"}, status=status.HTTP_404_NOT_FOUND)

        panier.save()
        serializer = PanierSerializer(panier)
        return Response(serializer.data)

    def delete(self, request):
        """
        Remove an item from the cart.
        Expected body: { "book_id": 1 }
        """
        book_id = request.data.get('book_id')
        if book_id is None:
            return Response({"error": "book_id is required"}, status=status.HTTP_400_BAD_REQUEST)

        panier, _ = Panier.objects.get_or_create(user=request.user)
        before_len = len(panier.items)
        panier.items = [i for i in panier.items if int(i.get('book_id')) != int(book_id)]
        panier.save()
        after_len = len(panier.items)

        if before_len == after_len:
            return Response({"error": "Item not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = PanierSerializer(panier)
        return Response(serializer.data)


class CommandeCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        """
        Create an order from the user's cart.
        Body: { "adresse_livraison": "...", "notes": "..." }
        """
        panier, _ = Panier.objects.get_or_create(user=request.user)

        if not panier.items:
            return Response({"error": "Panier vide"}, status=status.HTTP_400_BAD_REQUEST)

        total = Decimal(str(panier.calculate_total()))

        commande = Commande.objects.create(
            user=request.user,
            items=panier.items,
            total=total,
            adresse_livraison=request.data.get('adresse_livraison', ''),
            notes=request.data.get('notes', '')
        )

        # Clear cart
        panier.items = []
        panier.save()

        serializer = CommandeSerializer(commande)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CommandeListView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        commandes = Commande.objects.filter(user=request.user).order_by('-created_at')
        serializer = CommandeSerializer(commandes, many=True)
        return Response(serializer.data)
