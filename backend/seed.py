"""
Database initialization and seeding script
Run this script to create tables and seed initial data
"""

import os
import sys
from datetime import datetime
from dotenv import load_dotenv

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

load_dotenv()

from app import create_app, db
from models import User, Product, Review

def seed_database():
    """Seed database with initial data"""
    app = create_app()
    
    with app.app_context():
        # Create tables
        print("Creating tables...")
        db.create_all()
        
        # Check if data already exists
        if User.query.first():
            print("Database already has data. Skipping seed.")
            return
        
        print("Seeding database...")
        
        # Create admin user
        admin = User(
            username='admin',
            email='admin@ecommerce.com',
            full_name='Admin User',
            is_admin=True
        )
        admin.set_password('admin123')
        db.session.add(admin)
        
        # Create regular user
        user = User(
            username='customer',
            email='customer@ecommerce.com',
            full_name='John Doe',
            phone='1234567890',
            address='123 Main St',
            city='New York',
            country='USA',
            postal_code='10001'
        )
        user.set_password('customer123')
        db.session.add(user)
        
        db.session.flush()
        
        # Create products
        products = [
            Product(
                name='Wireless Headphones',
                description='High-quality wireless headphones with noise cancellation',
                price=199.99,
                original_price=249.99,
                category='Electronics',
                stock=50,
                image_url='https://via.placeholder.com/300x300?text=Headphones',
                rating=4.5
            ),
            Product(
                name='Smart Watch',
                description='Fitness tracking and smart notifications',
                price=299.99,
                original_price=349.99,
                category='Electronics',
                stock=30,
                image_url='https://via.placeholder.com/300x300?text=SmartWatch',
                rating=4.3
            ),
            Product(
                name='USB-C Cable',
                description='Fast charging USB-C cable 3 pack',
                price=24.99,
                original_price=34.99,
                category='Accessories',
                stock=100,
                image_url='https://via.placeholder.com/300x300?text=USB-C',
                rating=4.8
            ),
            Product(
                name='Laptop Stand',
                description='Adjustable aluminum laptop stand',
                price=49.99,
                original_price=69.99,
                category='Accessories',
                stock=40,
                image_url='https://via.placeholder.com/300x300?text=LaptopStand',
                rating=4.6
            ),
            Product(
                name='Mechanical Keyboard',
                description='RGB Mechanical Gaming Keyboard',
                price=129.99,
                original_price=179.99,
                category='Electronics',
                stock=25,
                image_url='https://via.placeholder.com/300x300?text=Keyboard',
                rating=4.7
            ),
            Product(
                name='Wireless Mouse',
                description='Ergonomic wireless mouse with precision tracking',
                price=39.99,
                original_price=59.99,
                category='Accessories',
                stock=60,
                image_url='https://via.placeholder.com/300x300?text=Mouse',
                rating=4.4
            ),
            Product(
                name='4K Webcam',
                description='Crystal clear 4K webcam for streaming',
                price=149.99,
                original_price=199.99,
                category='Electronics',
                stock=20,
                image_url='https://via.placeholder.com/300x300?text=Webcam',
                rating=4.5
            ),
            Product(
                name='Phone Case',
                description='Durable protective phone case',
                price=19.99,
                original_price=29.99,
                category='Accessories',
                stock=150,
                image_url='https://via.placeholder.com/300x300?text=PhoneCase',
                rating=4.2
            ),
        ]
        
        for product in products:
            db.session.add(product)
        
        db.session.flush()
        
        # Create reviews
        reviews = [
            Review(
                user_id=user.id,
                product_id=products[0].id,
                rating=5,
                title='Excellent sound quality',
                comment='Amazing headphones, great noise cancellation!',
                is_verified_purchase=False
            ),
            Review(
                user_id=user.id,
                product_id=products[1].id,
                rating=4,
                title='Good watch',
                comment='Very good fitness tracking, battery lasts long',
                is_verified_purchase=False
            ),
        ]
        
        for review in reviews:
            db.session.add(review)
        
        # Commit all data
        db.session.commit()
        
        print("Database seeded successfully!")
        print(f"Admin user: admin / admin123")
        print(f"Customer user: customer / customer123")

if __name__ == '__main__':
    seed_database()
