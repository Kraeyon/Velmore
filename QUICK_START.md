# Quick Start Guide - Admin Dashboard

## 🚀 Server is Running!
Your server is already running at: **http://127.0.0.1:8000/**

## 📋 Quick Access Links

### Admin Pages:
- **Dashboard**: http://127.0.0.1:8000/admin-dashboard/
- **Inventory**: http://127.0.0.1:8000/admin-dashboard/inventory/
- **History**: http://127.0.0.1:8000/admin-dashboard/history/
- **Orders**: http://127.0.0.1:8000/admin-dashboard/orders/
- **Chat**: http://127.0.0.1:8000/admin-dashboard/chat/

### Login:
- **Login Page**: http://127.0.0.1:8000/login/

## ✅ What's Working

### Inventory Management
- ✅ View all products (5 sample products loaded)
- ✅ Add new products
- ✅ Edit existing products
- ✅ Delete products
- ✅ Filter by category (Paper Materials, Apparel, Ink Cartridge)
- ✅ Filter by status (In Stock, Low Stock, Out of Stock)
- ✅ Search products

### History Tracking
- ✅ View all system logs (3 sample logs loaded)
- ✅ Filter by date
- ✅ Filter by action type
- ✅ Filter by user
- ✅ Automatic logging of all changes

### Dashboard
- ✅ Real-time statistics
- ✅ Order counts
- ✅ Sales totals
- ✅ Recent activity

### Orders
- ✅ View all bookings
- ✅ Filter by status
- ✅ Search functionality

## 🎯 First Steps

1. **Login**
   - Go to: http://127.0.0.1:8000/login/
   - Use your staff account
   - If you don't have one, create it:
     ```bash
     python manage.py createsuperuser
     ```

2. **View Inventory**
   - Go to: http://127.0.0.1:8000/admin-dashboard/inventory/
   - You should see 5 sample products

3. **Add a Product**
   - Click "+ Add Product"
   - Fill in the form
   - Click "Add Product"
   - Check the history page to see it logged

4. **View History**
   - Go to: http://127.0.0.1:8000/admin-dashboard/history/
   - You should see 3+ logs (including your new product)

## 📊 Sample Data Loaded

### Products:
1. **A4 Glossy Sticker Paper** - 120 units (In Stock) - ₱50.00
2. **White Round Neck T-shirt** - 12 units (Low Stock) - ₱60.00
3. **CMYK Yellow Ink 500ml** - 0 units (Out of Stock) - ₱300.00
4. **Vinyl Sticker Roll** - 45 units (In Stock) - ₱150.00
5. **Black Polo Shirt** - 8 units (Low Stock) - ₱120.00

### System Logs:
1. Product created
2. Product updated
3. Product deleted

## 🔧 Common Commands

### Stop Server:
Press `CTRL+C` in the terminal

### Start Server:
```bash
python manage.py runserver
```

### Add More Sample Data:
```bash
python add_sample_data.py
```

### Create Admin User:
```bash
python manage.py createsuperuser
```

### Make User Staff:
```bash
python manage.py shell
```
Then:
```python
from django.contrib.auth.models import User
user = User.objects.get(username='your_username')
user.is_staff = True
user.save()
exit()
```

## 📁 Important Files

- **Models**: `chat/models/inventory.py`, `chat/models/booking.py`
- **Views**: `chat/views/admin_views.py`
- **Forms**: `chat/forms.py`
- **URLs**: `chat/urls/urls.py`
- **Templates**: `chat/templates/chat/admin_*.html`

## 🐛 Troubleshooting

### Can't access admin pages?
- Make sure you're logged in
- Make sure your user has `is_staff=True`

### No products showing?
- Run: `python add_sample_data.py`

### Database errors?
- Check `.env` file for correct credentials
- Make sure PostgreSQL is running

### Server not starting?
- Check if port 8000 is already in use
- Run: `python manage.py runserver 8001` (use different port)

## 📚 Documentation

- **Full Setup Guide**: `ADMIN_SETUP.md`
- **Testing Guide**: `TEST_ADMIN.md`
- **Implementation Details**: `IMPLEMENTATION_SUMMARY.md`

## 🎉 You're All Set!

Everything is configured and ready to use. Just login and start managing your inventory!

**Current Status**: ✅ Server Running | ✅ Database Connected | ✅ Sample Data Loaded
