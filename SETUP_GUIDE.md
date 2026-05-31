# Complete Setup Guide - E-Commerce Application

This guide will walk you through setting up the entire e-commerce application from scratch.

## System Requirements

- **Operating System**: Windows, macOS, or Linux
- **Python**: 3.8 or higher
- **Node.js**: 16.0 or higher
- **npm/yarn/pnpm**: Latest version
- **MySQL**: 5.7 or higher
- **Git**: Latest version

## Part 1: Backend Setup (Flask + MySQL)

### Step 1.1: Install Python and MySQL

**Windows:**
```bash
# Download from python.org and nodejs.org
# Run installers and follow prompts
# Ensure to check "Add to PATH" during installation

# For MySQL, download from mysql.com/downloads
# Run installer and complete setup
```

**macOS:**
```bash
# Using Homebrew
brew install python3
brew install mysql
brew services start mysql
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3 python3-pip mysql-server
sudo service mysql start
```

### Step 1.2: Create MySQL Database

Open MySQL command line:

```bash
mysql -u root -p
# Enter password when prompted

# In MySQL:
CREATE DATABASE ecommerce_db;
CREATE USER 'ecommerce_user'@'localhost' IDENTIFIED BY 'secure_password';
GRANT ALL PRIVILEGES ON ecommerce_db.* TO 'ecommerce_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

### Step 1.3: Clone and Navigate to Backend

```bash
cd /path/to/project
cd backend
```

### Step 1.4: Create Python Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 1.5: Install Python Dependencies

```bash
pip install -r requirements.txt
```

Expected output:
```
Successfully installed Flask-3.0.0 SQLAlchemy-2.0.23 ...
```

### Step 1.6: Configure Environment Variables

```bash
cp .env.example .env

```

Edit `.env` file:

```env
# Database Configuration
MYSQL_HOST=localhost
MYSQL_USER=ecommerce_user
MYSQL_PASSWORD=secure_password
MYSQL_DATABASE=ecommerce_db
MYSQL_PORT=3306

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-super-secret-key-change-this-in-production
JWT_SECRET_KEY=your-jwt-secret-key-change-this-in-production
JWT_ALGORITHM=HS256

# CORS Configuration
FRONTEND_URL=http://localhost:3000

# API Configuration
API_PORT=5000
```

### Step 1.7: Initialize Database

```bash
python seed.py
```

Expected output:
```
Creating tables...
Seeding database...
Database seeded successfully!
Admin user: admin / admin123
Customer user: customer / customer123
```

### Step 1.8: Start Backend Server

```bash
python app.py
```

Expected output:
```
WARNING in app.run() is not recommended for production use. Use a production WSGI server instead.
 * Running on http://0.0.0.0:5000
```

✅ Backend is now running at `http://localhost:5000`

## Part 2: Frontend Setup (React + Vite)

### Step 2.1: Open New Terminal Window

Keep the backend running and open a new terminal/command prompt

### Step 2.2: Navigate to Frontend

```bash
cd /path/to/project
cd frontend
```

### Step 2.3: Install Dependencies

```bash
npm install
# or
yarn install
# or
pnpm install
```

This will take 2-5 minutes. Expected output:
```
added 500+ packages in 1m30s
```

### Step 2.4: Start Development Server

```bash
npm run dev
# or
yarn dev
# or
pnpm dev
```

Expected output:
```
VITE v5.0.0 ready in 123 ms

➜  Local:   http://localhost:3000/
➜  press h to show help
```

✅ Frontend is now running at `http://localhost:3000`

## Part 3: Testing the Application

### Step 3.1: Open in Browser

Go to `http://localhost:3000` in your web browser

### Step 3.2: Login with Demo Account

- **Email**: admin@ecommerce.com
- **Password**: admin123

Or register a new account

### Step 3.3: Test Features

1. **Browse Products**: Click on products in the home page
2. **View Product Details**: Click on a product to see full details and reviews
3. **Add to Cart**: Click "Add to Cart" button
4. **View Cart**: Click shopping cart icon in header
5. **Checkout**: Fill in shipping details and complete checkout
6. **View Orders**: Go to "Orders" to see order history
7. **Leave Reviews**: On product page, scroll to reviews section

### Step 3.4: Test Admin Features

Using admin account (admin@ecommerce.com):
- Go to `/admin` (if implemented)
- Manage products
- View all orders
- Update order status

## Part 4: Project Structure Overview

```
ecommerce/
├── backend/
│   ├── app.py                 # Flask main app - STARTS HERE
│   ├── models.py              # Database models (User, Product, Order, etc)
│   ├── config.py              # Configuration settings
│   ├── utils.py               # Auth utilities (JWT, decorators)
│   ├── seed.py                # Database initialization
│   ├── routes_*.py            # API endpoints organized by feature
│   ├── requirements.txt       # Python dependencies
│   └── .env                   # Environment variables (CREATE THIS)
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx            # Main app component
│   │   ├── main.jsx           # React entry point
│   │   ├── api/
│   │   │   └── client.js      # Axios API client
│   │   ├── components/        # Reusable components
│   │   ├── contexts/          # Auth & Cart contexts
│   │   ├── hooks/             # Custom React hooks
│   │   └── pages/             # Page components
│   ├── vite.config.js         # Vite configuration
│   ├── tailwind.config.js    # Tailwind CSS config
│   ├── package.json           # Node dependencies
│   └── index.html             # HTML entry point
│
└── README.md                  # Main documentation
```

## Part 5: API Endpoints Reference

### Authentication
```
POST   /api/auth/register         - Create new account
POST   /api/auth/login            - Login user
GET    /api/auth/me               - Get current user info
```

### Products
```
GET    /api/products              - List all products
GET    /api/products/1            - Get product details
GET    /api/products/categories   - Get all categories
POST   /api/products              - Create product (admin)
PUT    /api/products/1            - Update product (admin)
DELETE /api/products/1            - Delete product (admin)
```

### Cart
```
GET    /api/cart                  - Get shopping cart
POST   /api/cart/add              - Add item to cart
PUT    /api/cart/1                - Update cart item
DELETE /api/cart/1                - Remove from cart
POST   /api/cart/clear            - Clear entire cart
```

### Orders
```
GET    /api/orders                - Get user's orders
GET    /api/orders/1              - Get order details
POST   /api/orders/checkout       - Create order
POST   /api/orders/1/cancel       - Cancel order
```

### Reviews
```
GET    /api/reviews/product/1     - Get product reviews
POST   /api/reviews               - Create review
DELETE /api/reviews/1             - Delete review
```

## Part 6: Troubleshooting

### Backend Issues

**Error: "Address already in use"**
```bash
# Port 5000 is already in use
# Option 1: Kill the process on port 5000
lsof -i :5000
kill -9 <PID>

# Option 2: Change port in backend/.env
API_PORT=5001
```

**Error: "Can't connect to MySQL server"**
```bash
# Check MySQL is running
mysql -u root -p

# If not running:
# Windows: net start MySQL80 (or your version)
# macOS: brew services start mysql
# Linux: sudo service mysql start
```

**Error: "No module named 'flask'"**
```bash
# Virtual environment not activated
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

# Then reinstall dependencies
pip install -r requirements.txt
```

### Frontend Issues

**Error: "Cannot find module"**
```bash
# Clear cache and reinstall
rm -rf node_modules
npm install
```

**Error: "Port 3000 already in use"**
```bash
# Kill process on port 3000
lsof -i :3000
kill -9 <PID>

# Or specify different port
npm run dev -- --port 3001
```

**Error: "Cannot GET /api/*"**
```bash
# Backend is not running
# Make sure backend is started in another terminal
# Check backend is on http://localhost:5000
```

### Database Issues

**Error: "Unknown database"**
```bash
# Create the database
mysql -u root -p

CREATE DATABASE ecommerce_db;
EXIT;

# Then run seed script
python seed.py
```

**Error: "Access denied for user"**
```bash
# Check database credentials in backend/.env
# Update credentials to match your MySQL setup
```

## Part 7: Development Workflow

### Making Changes to Backend

1. Edit file in `backend/` directory
2. Server will NOT auto-reload for Python changes
3. Stop server (Ctrl+C) and restart: `python app.py`

### Making Changes to Frontend

1. Edit file in `frontend/src/` directory
2. Server will auto-reload (Hot Module Replacement)
3. Changes appear instantly in browser

### Testing API

Use Postman or curl:

```bash
# Test login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"customer@ecommerce.com","password":"customer123"}'

# Get products
curl http://localhost:5000/api/products

# Get products with filters
curl "http://localhost:5000/api/products?category=Electronics&sort_by=price"
```

## Part 8: Next Steps

### Learning Paths

1. **Backend Developer**
   - Study `models.py` for database structure
   - Explore `routes_*.py` for API design
   - Understand `utils.py` for authentication

2. **Frontend Developer**
   - Study `pages/` for page structure
   - Explore `components/` for reusable components
   - Understand `contexts/` for state management

3. **Full-Stack Developer**
   - Run backend and frontend simultaneously
   - Make changes and test end-to-end
   - Practice debugging with browser DevTools

### Customization Ideas

- [ ] Add product images upload
- [ ] Implement real payment gateway (Stripe)
- [ ] Add email notifications
- [ ] Implement user favorites/wishlist
- [ ] Add product search with Elasticsearch
- [ ] Create admin dashboard
- [ ] Add product recommendations
- [ ] Implement user ratings
- [ ] Add inventory management
- [ ] Create API documentation with Swagger

### Deployment

For production deployment, see:
- **Backend**: Use Gunicorn/uWSGI
- **Frontend**: Build and deploy to Vercel/Netlify
- **Database**: Use managed MySQL service (AWS RDS)
- **Hosting**: Use cloud providers (AWS, Google Cloud, Azure)

## Part 9: Database Schema

### Users
```sql
id, username, email, password_hash, full_name, phone,
address, city, country, postal_code, is_admin, is_active,
created_at, updated_at
```

### Products
```sql
id, name, description, price, original_price, category,
stock, image_url, rating, is_active, created_at, updated_at
```

### CartItems
```sql
id, user_id, product_id, quantity, added_at
```

### Orders
```sql
id, user_id, order_number, total_amount, status,
payment_status, shipping_address, shipping_city,
shipping_country, shipping_postal_code, notes,
created_at, updated_at
```

### OrderItems
```sql
id, order_id, product_id, quantity, price, created_at
```

### Reviews
```sql
id, user_id, product_id, rating, title, comment,
is_verified_purchase, created_at, updated_at
```

## Part 10: Important Notes

### Security
- Change SECRET_KEY and JWT_SECRET_KEY in production
- Use environment variables for sensitive data
- Enable HTTPS in production
- Use strong database passwords
- Implement rate limiting
- Add input validation and sanitization

### Performance
- Use database indexing
- Implement caching with Redis
- Optimize queries
- Use pagination
- Minimize API calls

### Best Practices
- Keep backend and frontend running separately during development
- Use version control (Git)
- Document your API changes
- Write tests
- Follow PEP 8 for Python
- Follow ESLint rules for JavaScript

---

## Quick Reference

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate  # macOS/Linux
# or venv\Scripts\activate  # Windows
python app.py
# Visit: http://localhost:5000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm install  # First time only
npm run dev
# Visit: http://localhost:3000
```

**Demo Login:**
- Email: admin@ecommerce.com
- Password: admin123

**Database:**
```bash
mysql -u root -p
USE ecommerce_db;
SHOW TABLES;
```

---

**You're all set! Happy coding! 🚀**
