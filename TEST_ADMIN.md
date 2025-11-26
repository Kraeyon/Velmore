# Admin Dashboard Testing Guide

## Server Status
✅ Server is running at http://127.0.0.1:8000/

## Test Credentials
Use your existing admin account or create one:
```bash
python manage.py createsuperuser
```

## Testing Checklist

### 1. Login
- Go to: http://127.0.0.1:8000/login/
- Login with staff account (is_staff=True)
- Should redirect to admin dashboard

### 2. Dashboard (http://127.0.0.1:8000/admin-dashboard/)
✅ Should display:
- Total Orders Today
- Pending Orders
- Completed Orders
- Total Sales
- Recent Orders table
- Activity Log

### 3. Inventory (http://127.0.0.1:8000/admin-dashboard/inventory/)
✅ Should display:
- 5 sample products
- Statistics: Total Products (5), Low Stock (2), Out of Stock (1)
- Filter by category
- Search functionality
- Add Product button
- Edit/Delete buttons for each product

#### Test Add Product:
1. Click "+ Add Product"
2. Fill in:
   - Product Name: "Test Product"
   - Category: "Paper Materials"
   - Stock Quantity: 50
   - Selling Price: 100.00
   - Description: "Test description"
3. Click "Add Product"
4. Should see success message and new product in list

#### Test Edit Product:
1. Click "Edit" on any product
2. Change stock quantity
3. Click "Update Product"
4. Should see updated values

#### Test Delete Product:
1. Click "Delete" on test product
2. Confirm deletion
3. Product should be removed

#### Test Filters:
1. Select "Paper Materials" from category dropdown
2. Should show only paper products
3. Select "Low Stock" from status dropdown
4. Should show only products with stock < 20

#### Test Search:
1. Type "shirt" in search box
2. Press Enter
3. Should show only t-shirt products

### 4. History (http://127.0.0.1:8000/admin-dashboard/history/)
✅ Should display:
- 3 sample system logs
- Filter by date, type, user
- All CRUD operations logged

#### Test Filters:
1. Select "Created" from type dropdown
2. Should show only creation logs
3. Enter date in date filter
4. Should filter by that date

### 5. Orders (http://127.0.0.1:8000/admin-dashboard/orders/)
✅ Should display:
- Orders table (may be empty initially)
- Filter by status
- Search functionality

### 6. Chat (http://127.0.0.1:8000/admin-dashboard/chat/)
✅ Should display:
- Chat interface (UI only, backend not implemented)
- Customer list sidebar
- Message area

## Database Verification

### Check Products in Database:
```sql
SELECT * FROM product;
```
Should show 5 products.

### Check System Logs:
```sql
SELECT * FROM systemlog ORDER BY timestamp DESC;
```
Should show all logged actions.

### Check Bookings/Orders:
```sql
SELECT * FROM booking;
```
May be empty initially.

## Expected Behavior

### Stock Status Colors:
- **Green (In Stock)**: stockquantity >= 20
- **Yellow (Low Stock)**: 0 < stockquantity < 20
- **Red (Out of Stock)**: stockquantity = 0

### Sample Data:
1. A4 Glossy Sticker Paper - 120 units (In Stock)
2. White Round Neck T-shirt - 12 units (Low Stock)
3. CMYK Yellow Ink 500ml - 0 units (Out of Stock)
4. Vinyl Sticker Roll - 45 units (In Stock)
5. Black Polo Shirt - 8 units (Low Stock)

## Troubleshooting

### Can't Login?
- Make sure user has `is_staff=True`
- Check in Django admin: http://127.0.0.1:8000/admin/
- Or use: `python manage.py shell`
  ```python
  from django.contrib.auth.models import User
  user = User.objects.get(username='your_username')
  user.is_staff = True
  user.save()
  ```

### No Products Showing?
- Run: `python add_sample_data.py`
- Check database connection in `.env`

### Database Errors?
- Verify PostgreSQL is running
- Check credentials in `.env` file
- Run: `python manage.py migrate`

## Features Implemented

✅ **Inventory Management**
- Full CRUD operations
- Real-time stock status
- Category filtering
- Search functionality
- Automatic logging

✅ **History Tracking**
- All changes logged to systemlog table
- Filter by date, type, user
- Detailed descriptions

✅ **Dashboard Statistics**
- Real-time order counts
- Sales totals
- Recent activity

✅ **Orders Management**
- View all bookings
- Filter by status
- Search by customer

✅ **Database Integration**
- Connected to PostgreSQL
- Uses existing schema
- No table modifications needed

## Next Steps

1. Test all CRUD operations
2. Verify logging works
3. Check filters and search
4. Test with multiple users
5. Add more sample data if needed

## Success Criteria

- ✅ Can add products
- ✅ Can edit products
- ✅ Can delete products
- ✅ Filters work correctly
- ✅ Search works
- ✅ History logs all actions
- ✅ Dashboard shows statistics
- ✅ No database errors
