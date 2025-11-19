from books.models import Book
from datetime import date

# Créer des livres de test
books_data = [
    {
        'titre': 'Le Petit Prince',
        'auteur': 'Antoine de Saint-Exupéry',
        'description': 'Un conte philosophique et poétique sous l\'apparence d\'un conte pour enfants.',
        'prix': 15.99,
        'isbn': '9782070612758',
        'nombre_pages': 96,
        'langue': 'Français',
        'editeur': 'Gallimard',
        'date_publication': date(1943, 4, 6),
        'stock': 25
    },
    {
        'titre': '1984',
        'auteur': 'George Orwell',
        'description': 'Un roman dystopique décrivant un régime totalitaire.',
        'prix': 19.99,
        'isbn': '9782070368228',
        'nombre_pages': 432,
        'langue': 'Français',
        'editeur': 'Gallimard',
        'date_publication': date(1949, 6, 8),
        'stock': 15
    },
    {
        'titre': 'L\'Étranger',
        'auteur': 'Albert Camus',
        'description': 'Un roman qui explore l\'absurdité de l\'existence humaine.',
        'prix': 12.50,
        'isbn': '9782070360024',
        'nombre_pages': 186,
        'langue': 'Français',
        'editeur': 'Gallimard',
        'date_publication': date(1942, 1, 1),
        'stock': 30
    },
    {
        'titre': 'Harry Potter à l\'école des sorciers',
        'auteur': 'J.K. Rowling',
        'description': 'Le premier tome des aventures du jeune sorcier Harry Potter.',
        'prix': 22.00,
        'isbn': '9782070584628',
        'nombre_pages': 320,
        'langue': 'Français',
        'editeur': 'Gallimard Jeunesse',
        'date_publication': date(1997, 6, 26),
        'stock': 40
    },
    {
        'titre': 'Le Seigneur des Anneaux',
        'auteur': 'J.R.R. Tolkien',
        'description': 'Une épopée fantastique dans la Terre du Milieu.',
        'prix': 35.00,
        'isbn': '9782267008504',
        'nombre_pages': 1200,
        'langue': 'Français',
        'editeur': 'Christian Bourgois',
        'date_publication': date(1954, 7, 29),
        'stock': 20
    },
]

# Créer les livres
for book_data in books_data:
    book, created = Book.objects.get_or_create(
        isbn=book_data['isbn'],
        defaults=book_data
    )
    if created:
        print(f"✓ Livre créé: {book.titre}")
    else:
        print(f"- Livre existant: {book.titre}")

print(f"\nTotal de livres dans la base: {Book.objects.count()}")