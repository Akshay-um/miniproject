# shop/management/commands/seed_db.py
from django.core.management.base import BaseCommand
from shop.models import Product

class Command(BaseCommand):
    help = 'Seeds the database with sample products'

    def handle(self, *args, **kwargs):
        # Optional: Clear existing products to avoid duplicates
        # Product.objects.all().delete()

        products = [
            {"title": "Navel Oranges", "description": "Juicy oranges.", "price": 2.00, "image_url": "https://images.unsplash.com/photo-1547514701-42782101795e?w=600"},
            {"title": "Green Grapes", "description": "Sweet seedless grapes.", "price": 3.50, "image_url":"https://images.unsplash.com/photo-1542332213-9b5a5a3fad35?w=600"},
        ]

        for p in products:
            Product.objects.get_or_create(title=p['title'], defaults=p)
        
        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))