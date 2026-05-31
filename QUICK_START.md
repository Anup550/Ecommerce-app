# ⚡ Quick Start - E-Commerce Application

Get your e-commerce platform running in 10 minutes!

## 🚀 5-Minute Setup

### Prerequisites Check
```bash
python --version     # Should be 3.8+
node --version       # Should be 16+
npm --version        # Latest version
mysql --version      # Should be 5.7+
```

### Step 1: Database Setup (2 minutes)
```bash
mysql -u root -p
CREATE DATABASE ecommerce_db;
EXIT;
```

### Step 2: Backend Setup (3 minutes)
```bash
cd backend
python -m venv venv
source venv/bin/activate  # macOS/Linux
# or venv\Scripts\activate  # Windows
cp .env.example .env
# Edit .env with your MySQL credentials
pip install -r requirements.txt
python seed.py
python app.py
```

✅ Backend ready at http://localhost:5000

### Step 3: Frontend Setup (2 minutes - in new terminal)
```bash
cd frontend
npm install
npm run dev
```

✅ Frontend ready at http://localhost:3000

## 🎯 Test Immediately

Open http://localhost:3000 and login:
- **Email**: admin@ecommerce.com
- **Password**: admin123

## 📁 What You Have

**Backend (Flask):**
- 6 database models (User, Product, Order, etc)
- 25+ API endpoints
- JWT authentication
- Admin controls

**Frontend (React):**
- Product catalog with filters
- Shopping cart
- Checkout process
- Order tracking
- Product reviews
- Responsive design

## 🔑 Key Features

✅ User registration & login
✅ Product browsing with search/filter
✅ Shopping cart management
✅ Order checkout & history
✅ Product reviews & ratings
✅ Admin product management
✅ Order status tracking
✅ Responsive mobile design

## 📚 Documentation

- `README.md` - Main project overview
- `SETUP_GUIDE.md` - Detailed setup instructions
- `backend/README.md` - Backend API documentation
- `frontend/README.md` - Frontend component guide

## 🆘 Troubleshooting

### Backend won't start?
```bash
# Make sure MySQL is running
mysql -u root -p

# Check Python dependencies
pip install -r requirements.txt

# Check port 5000 is free
lsof -i :5000
```

### Frontend won't start?
```bash
# Clear and reinstall
rm -rf node_modules
npm install
npm run dev
```

### Can't connect to database?
```bash
# Create database
mysql -u root -p
CREATE DATABASE ecommerce_db;

# Run seed script
python seed.py
```

## 📝 Demo Features to Try

1. **Browse Products**: Home page shows 8 sample products
2. **Search**: Use search bar to find products
3. **Filter**: Filter by category, price, or rating
4. **View Details**: Click product for full details and reviews
5. **Add to Cart**: Add items and view cart total
6. **Checkout**: Complete order with shipping info
7. **Leave Review**: Rate products you've "purchased"
8. **Track Orders**: View order history and status

## 🎓 Learning Resources

**Backend Developers:**
- Study database schema in `backend/models.py`
- Explore REST API design in `backend/routes_*.py`
- Learn JWT auth in `backend/utils.py`

**Frontend Developers:**
- Understand React contexts in `frontend/src/contexts/`
- Explore component structure in `frontend/src/components/`
- Learn API integration in `frontend/src/api/client.js`

## 🛠 Development Tips

### Making Backend Changes
```bash
# Edit file in backend/
# Restart: Stop (Ctrl+C) and run: python app.py
```

### Making Frontend Changes
```bash
# Edit file in frontend/src/
# Auto-reloads with hot module replacement
```

### Testing API
```bash
# Test login endpoint
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@ecommerce.com","password":"admin123"}'
```

## 📊 Project Statistics

- **Backend**: ~800 lines of Python
- **Frontend**: ~600 lines of React
- **Database**: 6 tables, 25+ relations
- **API Endpoints**: 25+ endpoints
- **Components**: 10+ React components
- **Total Setup Time**: ~10 minutes

## 🎯 Next Steps

1. ✅ Get the app running (done!)
2. 📚 Read through documentation
3. 🔍 Explore the codebase
4. 🛠 Make small modifications
5. 🚀 Deploy to production

## 🔐 Production Checklist

Before deploying:
- [ ] Change SECRET_KEY in backend/.env
- [ ] Change JWT_SECRET_KEY in backend/.env
- [ ] Set up proper database backup
- [ ] Enable HTTPS
- [ ] Configure CORS properly
- [ ] Add payment gateway (Stripe)
- [ ] Setup error monitoring
- [ ] Configure email service
- [ ] Setup automated testing
- [ ] Use production WSGI server (Gunicorn)

## 📞 Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| "Port already in use" | Kill process or use different port |
| "Can't connect to MySQL" | Check MySQL is running |
| "Module not found" | Run `pip install -r requirements.txt` |
| "npm ERR!" | Delete node_modules, run `npm install` |
| "CORS error" | Check backend is running and FRONTEND_URL is set |

## 💡 Pro Tips

1. Use Postman or Insomnia to test API endpoints
2. Use browser DevTools to debug React
3. Use SQLiteStudio to explore database
4. Keep terminal windows organized (backend, frontend, git)
5. Use Git to track changes

## 🎁 Bonus Features to Add

- [ ] Email notifications
- [ ] Product images upload
- [ ] Payment integration
- [ ] User wishlist
- [ ] Product recommendations
- [ ] Admin dashboard
- [ ] Analytics
- [ ] Search with Elasticsearch
- [ ] User ratings
- [ ] Inventory alerts

## 🤝 Contributing

1. Fork the repo
2. Create feature branch
3. Make changes
4. Test thoroughly
5. Submit pull request

## 📄 License

MIT - Feel free to use for learning and development

---

**Ready to code? Start with:** `python app.py` (backend) and `npm run dev` (frontend)

**Happy Coding! 🚀**
