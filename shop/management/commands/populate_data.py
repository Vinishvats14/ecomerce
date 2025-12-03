from django.core.management.base import BaseCommand
from shop.models import Product
from django.contrib.auth.models import User

class Command(BaseCommand):
    help = 'Populates the database with dummy data'

    def handle(self, *args, **kwargs):
        products = [
            {"name": "Laptop", "description": "High performance laptop for gaming and work. fast processor, 16gb ram.", "price": 1200.00, "category": "Electronics"},
            {"name": "Smartphone", "description": "Latest smartphone with great camera and battery life. 5g enabled.", "price": 800.00, "category": "Electronics"},
            {"name": "Headphones", "description": "Noise cancelling headphones with superior sound quality. wireless bluetooth.", "price": 200.00, "category": "Electronics"},
            {"name": "Running Shoes", "description": "Comfortable running shoes for marathon training. lightweight and durable.", "price": 100.00, "category": "Sports"},
            {"name": "Yoga Mat", "description": "Non-slip yoga mat for home workouts. eco-friendly material.", "price": 30.00, "category": "Sports"},
            {"name": "Coffee Maker", "description": "Automatic coffee maker for brewing fresh coffee. programmable timer.", "price": 50.00, "category": "Home"},
            {"name": "Blender", "description": "High speed blender for smoothies and shakes. easy to clean.", "price": 40.00, "category": "Home"},
            {"name": "T-Shirt", "description": "Cotton t-shirt with cool design. comfortable fit.", "price": 20.00, "category": "Clothing"},
            {"name": "Jeans", "description": "Classic denim jeans. durable and stylish.", "price": 60.00, "category": "Clothing"},
            {"name": "Watch", "description": "Elegant wrist watch. water resistant.", "price": 150.00, "category": "Accessories"},
        ]

        for p_data in products:
            Product.objects.get_or_create(name=p_data['name'], defaults=p_data)
            
        if not User.objects.filter(username='testuser').exists():
            User.objects.create_user('testuser', 'test@example.com', 'password123')
            
        self.stdout.write(self.style.SUCCESS('Successfully populated database'))
