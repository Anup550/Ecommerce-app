# E-Commerce Frontend

This is the React frontend for the e-commerce application.

## Project Structure

```
frontend/
├── src/
│   ├── api/
│   │   └── client.js          # API client with Axios
│   ├── components/
│   │   ├── Header.jsx         # Navigation header
│   │   ├── ProtectedRoute.jsx # Protected route wrapper
│   │   ├── ProductCard.jsx    # Product card component
│   │   ├── ReviewForm.jsx     # Review submission form
│   │   └── ReviewList.jsx     # Reviews display
│   ├── contexts/
│   │   ├── AuthContext.jsx    # Authentication context
│   │   └── CartContext.jsx    # Shopping cart context
│   ├── hooks/
│   │   └── useCustomHooks.js  # Custom hooks (useAuth, useCart)
│   ├── pages/
│   │   ├── Home.jsx           # Product listing page
│   │   ├── Login.jsx          # Login page
│   │   ├── Register.jsx       # Registration page
│   │   ├── ProductDetail.jsx  # Single product detail page
│   │   ├── Cart.jsx           # Shopping cart page
│   │   ├── Orders.jsx         # User orders list
│   │   └── OrderDetail.jsx    # Single order detail
│   ├── App.jsx                # Main app component
│   ├── main.jsx               # Entry point
│   ├── index.css              # Global styles
│   └── .env.example           # Environment variables example
├── index.html                 # HTML template
├── package.json               # Dependencies
├── vite.config.js            # Vite configuration
├── tailwind.config.js        # Tailwind CSS configuration
├── postcss.config.js         # PostCSS configuration
└── README.md                 # This file
```

## Setup Instructions

### 1. Install Dependencies

```bash
cd frontend
npm install
# or
yarn install
# or
pnpm install
```

### 2. Setup Environment

The frontend proxy is configured in `vite.config.js` to forward API calls to `http://localhost:5000`

### 3. Run Development Server

```bash
npm run dev
# or
yarn dev
# or
pnpm dev
```

The frontend will be available at `http://localhost:3000`

### 4. Build for Production

```bash
npm run build
```

## Features

### User Authentication
- Register new user account
- Login/Logout
- JWT token management
- Protected routes

### Product Catalog
- Browse all products with pagination
- Filter by category
- Search products by name/description
- Sort by price, rating, or newest
- View product details with reviews

### Shopping Cart
- Add products to cart
- Update quantity
- Remove items
- View cart total

### Checkout & Orders
- Checkout from cart
- Enter shipping address
- Create orders
- View order history
- View order details

### Reviews & Ratings
- View product reviews
- Create new reviews (logged-in users)
- Delete own reviews
- Filter reviews
- Verified purchase badge

### User Profile
- View profile information
- Update profile details
- Change password

## Technology Stack

- **React 18** - UI library
- **React Router v6** - Client-side routing
- **Axios** - HTTP client
- **Tailwind CSS** - Styling
- **Vite** - Build tool

## API Integration

The frontend communicates with the Flask backend via REST API:

- Base URL: `http://localhost:5000/api`
- Authentication: JWT token in Authorization header
- Request headers: `Content-Type: application/json`

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build

## Demo Accounts

```
Admin:
Email: admin@ecommerce.com
Password: admin123

Customer:
Email: customer@ecommerce.com
Password: customer123
```

## Features in Detail

### Navigation
- Header with logo, links, and user menu
- Cart icon with item count
- Responsive mobile menu

### Product Filtering
- Search by product name
- Filter by category
- Sort by price, rating, or date
- Pagination support

### Cart Management
- Real-time cart updates
- Quantity adjustment
- Remove items
- Cart persistence via context

### Checkout Process
- Enter shipping address
- Create order from cart
- Confirm order details
- Redirect to order confirmation

### Order Management
- View order history
- Filter orders by status
- View detailed order information
- Track order items and totals

### Reviews System
- Post reviews with rating
- Add review title and comment
- Delete own reviews
- View all product reviews
- Verified purchase indicator
