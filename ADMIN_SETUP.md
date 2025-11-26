# Admin Dashboard Setup Guide

## Overview
The admin dashboard has been updated to connect with the PostgreSQL database and provide full CRUD functionality for inventory management and system history tracking.

## What's New

### 1. Database Models
- **InventoryProduct**: Manages inventory items (products, materials, supplies)
- **Service**: Manages services offered
- **Booking**: Manages customer orders/bookings
- **AdminStaff**: Manages admin staff information
- **SystemLog**: Tracks all system changes and actions

### 2. Admin Pages

#### Dashboard (`/admin-dashboard/`)
- Real-time statistics (orders, sales, inventory)
- Recent orders display
- Activity logs

#### Inventory (`/admin-dashboard/inventory/`)
- View all inventory products
- Add new products
- Edit existing products
- Delete products
- Filter by category, status, supplier
- Search functionality
- Stock status indicators (In Stock, Low Stock, Out of Stock)

#### History (`/admin-dashboard/history/`)
- View all system logs
- Filter by date, action type, user
- Track all changes made in the system

#### Orders (`/admin-dashboard/orders/`)
- View all customer orders
- Filter by status
- Search by order ID or customer name

#### Chat (`/admin-dashboard/chat/`)
- Customer messaging interface (UI ready, backend to be implemented)

## Setup Instructions

### 1. Database Connection
Make sure your `.env` file has the correct PostgreSQL credentials:
```
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

### 2. Run Migrations
The models use `managed=False` to work with existing database tables, so no migrations are needed for the inventory models. However, run this to ensure Django's auth tables are set up:
```bash
python manage.py migrate
```

### 3. Add Sample Data (Optional)
To test the inventory and history features:
```bash
python manage.py shell < add_sample_data.py
```

### 4. Create Admin User
If you haven't already:
```bash
python manage.py createsuperuser
```

### 5. Run the Server
```bash
python manage.py runserver
```

## Features

### Inventory Management
- **Add Products**: Click "+ Add Product" button
- **Edit Products**: Click "Edit" on any product row
- **Delete Products**: Click "Delete" (with confirmation)
- **Search**: Type in search box and press Enter
- **Filter**: Use dropdowns for category, status, supplier
- **Stock Alerts**: Low stock items highlighted in yellow, out of stock in red

### History Tracking
- All inventory changes are automatically logged
- Filter logs by date, type, or user
- View detailed descriptions of each action

### Orders Management
- View all customer bookings
- Filter by order status
- Search by order ID or customer name

## Database Tables Used
- `product` - Inventory products
- `service` - Services offered
- `booking` - Customer orders
- `customer` - Customer information
- `adminstaff` - Admin staff details
- `systemlog` - System activity logs

## Notes
- The models use `managed=False` to prevent Django from trying to create/modify existing database tables
- All CRUD operations automatically create system logs
- Stock status is calculated dynamically:
  - In Stock: quantity >= 20
  - Low Stock: 0 < quantity < 20
  - Out of Stock: quantity = 0

## Troubleshooting

### Database Connection Issues
1. Check PostgreSQL is running
2. Verify credentials in `.env` file
3. Ensure database exists: `Velmore_APPDEV` or `postgres`

### No Data Showing
1. Run the sample data script
2. Check database has data: `SELECT * FROM product;`
3. Verify user has staff permissions: `user.is_staff = True`

### Permission Errors
- All admin pages require staff permissions
- Login with a staff user account
- Set `is_staff=True` for your user in Django admin

## Future Enhancements
- Real-time chat functionality
- Order status updates
- Email notifications
- Export reports (PDF, Excel)
- Advanced analytics dashboard
- Multi-user chat support
