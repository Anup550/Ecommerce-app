# E-Commerce Backend

This is the Flask backend for the e-commerce application.

## Project Structure

```
backend/
├── app.py                 # Main Flask application
├── config.py              # Configuration management
├── models.py              # Database models (SQLAlchemy)
├── seed.py                # Database seeding script
├── utils.py               # Utility functions (auth, helpers)
├── routes_auth.py         # Authentication endpoints
├── routes_products.py     # Product management endpoints
├── routes_cart.py         # Shopping cart endpoints
├── routes_orders.py       # Order management endpoints
├── routes_reviews.py      # Product review endpoints
├── routes_users.py        # User profile endpoints
├── requirements.txt       # Python dependencies
└── .env.example           # Environment variables example
```

## Setup Instructions

### 1. Create MySQL Database

```bash
mysql -u root -p
CREATE DATABASE ecommerce_db;
EXIT;
```

### 2. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 3. Setup Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and update with your database credentials:
```
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=ecommerce_db
MYSQL_PORT=3306
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your_secret_key_here
JWT_SECRET_KEY=your_jwt_secret_key_here
FRONTEND_URL=http://localhost:3000
API_PORT=5000
```

### 4. Initialize Database

```bash
python seed.py
```

This will:
- Create all database tables
- Create an admin user (admin / admin123)
- Create a test customer (customer / customer123)
- Seed sample products and reviews

### 5. Run the Application

```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user

### Products
- `GET /api/products` - Get products with filters and pagination
- `GET /api/products/<id>` - Get single product
- `GET /api/products/categories` - Get all categories
- `POST /api/products` - Create product (admin)
- `PUT /api/products/<id>` - Update product (admin)
- `DELETE /api/products/<id>` - Delete product (admin)

### Shopping Cart
- `GET /api/cart` - Get user's cart
- `POST /api/cart/add` - Add item to cart
- `PUT /api/cart/<id>` - Update cart item quantity
- `DELETE /api/cart/<id>` - Remove item from cart
- `POST /api/cart/clear` - Clear entire cart

### Orders
- `GET /api/orders` - Get user's orders
- `GET /api/orders/<id>` - Get order details
- `POST /api/orders/checkout` - Create order from cart
- `POST /api/orders/<id>/cancel` - Cancel pending order
- `GET /api/orders/admin/all` - Get all orders (admin)
- `PUT /api/orders/<id>/status` - Update order status (admin)

### Reviews
- `GET /api/reviews/product/<id>` - Get product reviews
- `POST /api/reviews` - Create review
- `DELETE /api/reviews/<id>` - Delete review

### Users
- `GET /api/users/profile` - Get user profile
- `PUT /api/users/profile` - Update user profile
- `PUT /api/users/password` - Change password

### Health
- `GET /health` - Health check

## Authentication

All protected endpoints require a JWT token in the Authorization header:
```
Authorization: Bearer <token>
```

## Database Models

### User
- id, username, email, password_hash, full_name, phone, address
- city, country, postal_code, is_admin, is_active
- created_at, updated_at

### Product
- id, name, description, price, original_price, category
- stock, image_url, rating, is_active, created_at, updated_at

### CartItem
- id, user_id, product_id, quantity, added_at

### Order
- id, user_id, order_number, total_amount, status
- payment_status, shipping_address, shipping_city
- shipping_country, shipping_postal_code, notes
- created_at, updated_at

### OrderItem
- id, order_id, product_id, quantity, price, created_at

### Review
- id, user_id, product_id, rating, title, comment
- is_verified_purchase, created_at, updated_at
