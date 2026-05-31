# Full-Stack E-Commerce Application

A complete, production-ready e-commerce platform built with React (frontend) and Flask (backend), with MySQL database.

## Project Structure

```
ecommerce/
├── frontend/                  # React frontend
│   ├── src/
│   │   ├── api/              # API client
│   │   ├── components/       # React components
│   │   ├── contexts/         # React contexts (Auth, Cart)
│   │   ├── hooks/            # Custom hooks
│   │   ├── pages/            # Page components
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
│
├── backend/                   # Flask backend
│   ├── app.py                # Main Flask app
│   ├── config.py             # Configuration
│   ├── models.py             # Database models
│   ├── seed.py               # Database seeding
│   ├── utils.py              # Utilities (auth, helpers)
│   ├── routes_auth.py        # Auth endpoints
│   ├── routes_products.py    # Product endpoints
│   ├── routes_cart.py        # Cart endpoints
│   ├── routes_orders.py      # Order endpoints
│   ├── routes_reviews.py     # Review endpoints
│   ├── routes_users.py       # User endpoints
│   ├── requirements.txt      # Python dependencies
│   ├── .env.example
│   └── README.md
│
└── README.md                  # This file
```

## Quick Start

### Prerequisites

- Python 3.8+
- Node.js 16+
- MySQL 5.7+
- Git

### 1. Setup MySQL Database

```bash
mysql -u root -p

CREATE DATABASE ecommerce_db;
EXIT;
```

### 2. Setup Backend

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Copy environment file
cp .env.example .env

# Edit .env with your MySQL credentials
nano .env
# Update MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DATABASE

# Install dependencies
pip install -r requirements.txt

# Initialize database
python seed.py

# Run backend server
python app.py
```

Backend will be available at: `http://localhost:5000`

### 3. Setup Frontend

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

Frontend will be available at: `http://localhost:3000`

## Features

### 🛍️ Shopping Features
- Product catalog with filtering and search
- Product detail pages with images and reviews
- Shopping cart management
- Checkout process
- Order history and tracking

### 👤 User Management
- User registration and login
- Profile management
- Password change
- Order history

### ⭐ Reviews & Ratings
- Product reviews with ratings
- Review creation and deletion
- Verified purchase indicator
- Review sorting

### 🔐 Authentication & Authorization
- JWT-based authentication
- Secure password hashing
- Admin user roles
- Protected routes

### 🛒 Admin Features
- Product management (create, read, update, delete)
- Order management and status tracking
- Admin dashboard
- User management

## API Endpoints

### Authentication
```
POST   /api/auth/register          - Register new user
POST   /api/auth/login             - User login
GET    /api/auth/me                - Get current user
```

### Products
```
GET    /api/products               - List all products with filters
GET    /api/products/<id>          - Get single product
GET    /api/products/categories    - Get all categories
POST   /api/products               - Create product (admin)
PUT    /api/products/<id>          - Update product (admin)
DELETE /api/products/<id>          - Delete product (admin)
```

### Shopping Cart
```
GET    /api/cart                   - Get user's cart
POST   /api/cart/add               - Add to cart
PUT    /api/cart/<id>              - Update cart item
DELETE /api/cart/<id>              - Remove from cart
POST   /api/cart/clear             - Clear cart
```

### Orders
```
GET    /api/orders                 - Get user's orders
GET    /api/orders/<id>            - Get order details
POST   /api/orders/checkout        - Create order
POST   /api/orders/<id>/cancel     - Cancel order
GET    /api/orders/admin/all       - Get all orders (admin)
PUT    /api/orders/<id>/status     - Update order status (admin)
```

### Reviews
```
GET    /api/reviews/product/<id>   - Get product reviews
POST   /api/reviews                - Create review
DELETE /api/reviews/<id>           - Delete review
```

### User Profile
```
GET    /api/users/profile          - Get user profile
PUT    /api/users/profile          - Update profile
PUT    /api/users/password         - Change password
```

## Database Schema

### Users Table
- id, username, email, password_hash, full_name, phone
- address, city, country, postal_code
- is_admin, is_active, created_at, updated_at

### Products Table
- id, name, description, price, original_price, category
- stock, image_url, rating, is_active, created_at, updated_at

### CartItems Table
- id, user_id, product_id, quantity, added_at

### Orders Table
- id, user_id, order_number, total_amount, status
- payment_status, shipping_address, shipping_city
- shipping_country, shipping_postal_code, notes
- created_at, updated_at

### OrderItems Table
- id, order_id, product_id, quantity, price, created_at

### Reviews Table
- id, user_id, product_id, rating, title, comment
- is_verified_purchase, created_at, updated_at

## Demo Accounts

```
Admin Account:
Email: admin@ecommerce.com
Password: admin123

Customer Account:
Email: customer@ecommerce.com
Password: customer123
```

## Technology Stack

### Frontend
- React 18
- React Router v6
- Axios (HTTP client)
- Tailwind CSS
- Vite (build tool)

### Backend
- Flask 3.0
- SQLAlchemy 2.0 (ORM)
- PyMySQL (MySQL driver)
- PyJWT (JWT authentication)
- Flask-CORS (CORS support)

### Database
- MySQL 5.7+

## Configuration

### Backend (.env)
```
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=ecommerce_db
MYSQL_PORT=3306
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your_secret_key
JWT_SECRET_KEY=your_jwt_secret_key
FRONTEND_URL=http://localhost:3000
API_PORT=5000
```

### Frontend (vite.config.js)
- Proxy: `/api` → `http://localhost:5000`
- Port: 3000

## File Sizes

- Backend: ~25KB of Python code
- Frontend: ~15KB of React code
- Total: ~40KB (excluding node_modules and dependencies)

## Performance

- Pagination support on products and orders
- Indexed database queries
- JWT token caching
- Cart context for efficient state management

## Security Features

- Password hashing with SHA-256
- JWT token-based authentication
- CORS configuration
- SQL injection prevention with ORM
- Protected admin routes
- Secure session management

## Troubleshooting

### Backend won't start
```bash
# Check if port 5000 is in use
lsof -i :5000

# Verify MySQL is running
mysql -u root -p

# Check Python version
python --version  # Should be 3.8+
```

### Frontend won't start
```bash
# Clear node_modules
rm -rf node_modules
npm install

# Check Node version
node --version  # Should be 16+
```

### Database connection error
```bash
# Verify credentials in .env
# Test MySQL connection
mysql -h localhost -u root -p

# Check database exists
SHOW DATABASES;
```

### CORS errors
```
# Make sure backend is running on http://localhost:5000
# Frontend proxy should be configured correctly
# Check FRONTEND_URL in backend .env
```

## Next Steps for Production

1. **Environment Variables**: Use secure methods to manage secrets
2. **Database**: Use managed database service (AWS RDS, Google Cloud SQL)
3. **SSL/TLS**: Enable HTTPS
4. **Payment Gateway**: Integrate Stripe or similar
5. **Caching**: Add Redis for session and cache management
6. **Monitoring**: Setup error tracking with Sentry
7. **CI/CD**: Setup automated testing and deployment
8. **Scaling**: Consider containerization with Docker
9. **CDN**: Use CDN for static assets
10. **Backup**: Setup automated database backups

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

MIT License - feel free to use this project for learning and development.

## Support

For issues or questions:
1. Check the documentation
2. Review existing issues
3. Create a new issue with details

## Author

Full-Stack E-Commerce Application
Built with ❤️ for learning and development

---

**Happy Coding! 🚀**
