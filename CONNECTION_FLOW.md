# 🔗 How Everything Connects - Connection Flow

## URL Routing Flow

```
Browser Request
     ↓
mysite/urls.py (Main URL Configuration)
     ↓
chat/urls/urls.py (App URLs)
     ↓
chat/views/account_login.py (View Functions)
     ↓
chat/templates/chat/*.html (Templates)
     ↓
Response to Browser
```

---

## 📍 Detailed Connection Map

### 1️⃣ **Main URL Configuration** (`mysite/urls.py`)
```python
urlpatterns = [
    path('admin/', admin.site.urls),           # Django admin
    path('', include('chat.urls.urls')),       # ← ALL your app URLs
    path('accounts/', include('django.contrib.auth.urls')),
]
```
**What it does:** Routes ALL requests starting with `/` to your chat app

---

### 2️⃣ **Chat App URLs** (`chat/urls/urls.py`)

| URL Path | View Function | Template | Purpose |
|----------|--------------|----------|---------|
| `/` | `landing_page()` | `landing.html` | **NEW Homepage** |
| `/login/` | `user_login()` | `login.html` | Sign in page |
| `/register/` | `user_register()` | `register.html` | Sign up page |
| `/dashboard/` | `dashboard()` | (redirects) | Auto-redirect to correct dashboard |
| `/my-dashboard/` | `user_dashboard()` | `user_dashboard.html` | Customer dashboard |
| `/admin-dashboard/` | `admin_dashboard()` | `admin_dashboard.html` | Admin dashboard |
| `/chat/` | `chat_home()` | `home.html` | Chat interface |
| `/rooms/` | `room_list()` | `rooms.html` | Room list |
| `/logout/` | LogoutView | (redirects) | Logout |

---

### 3️⃣ **View Functions** (`chat/views/account_login.py`)

#### `landing_page(request)` ⭐ NEW
```
IF user is logged in:
  IF admin → redirect to admin dashboard
  ELSE → redirect to user dashboard
ELSE:
  SHOW landing.html (homepage)
```

#### `user_login(request)`
```
IF already logged in → redirect to dashboard
IF POST request:
  Validate credentials
  Login user
  Redirect to appropriate dashboard
ELSE:
  SHOW login form
```

#### `user_register(request)`
```
IF already logged in → redirect to dashboard
IF POST request:
  Create new user
  Auto-login
  Redirect to user dashboard
ELSE:
  SHOW registration form
```

---

## 🎯 **User Journey Flow**

### **For New Visitors (Not Logged In)**
```
1. Visit http://127.0.0.1:8000/
   ↓
2. See landing.html (NEW homepage with products)
   ↓
3. Click "Sign In" button (upper right)
   ↓
4. Go to /login/ → login.html
   ↓
5. Enter credentials and login
   ↓
6. Redirect to /my-dashboard/ (user_dashboard.html)
```

### **Alternative: Sign Up Flow**
```
1. Visit http://127.0.0.1:8000/
   ↓
2. See landing.html
   ↓
3. Click "Get Started" or "Sign Up for free"
   ↓
4. Go to /register/ → register.html
   ↓
5. Fill out registration form
   ↓
6. Auto-login after registration
   ↓
7. Redirect to /my-dashboard/ (user_dashboard.html)
```

### **For Logged In Users**
```
Visit http://127.0.0.1:8000/
   ↓
landing_page() checks if authenticated
   ↓
IF regular user → redirect to /my-dashboard/
IF admin → redirect to /admin-dashboard/
```

---

## 🔗 **Template Links**

### In `landing.html`:
- **Sign In button** → `{% url 'chat:login' %}` → `/login/`
- **Get Started button** → `{% url 'chat:register' %}` → `/register/`
- **Sign Up for free button** → `{% url 'chat:register' %}` → `/register/`

### In `login.html`:
- After successful login → redirects to dashboard

### In `register.html`:
- After successful registration → redirects to `/my-dashboard/`

### In dashboards:
- Logout button → `{% url 'chat:logout' %}` → `/logout/`

---

## 📂 **File Structure Connection**

```
mysite/
├── urls.py ───────────────┐
                           ↓
chat/
├── urls/
│   └── urls.py ───────────┼─────────┐
│                          ↓         ↓
├── views/
│   └── account_login.py ──┤         │
│                          ↓         ↓
└── templates/
    └── chat/
        ├── landing.html ←─┘  (NEW - Homepage)
        ├── login.html ←──────┘
        ├── register.html
        ├── user_dashboard.html
        ├── admin_dashboard.html
        ├── home.html
        └── rooms.html
```

---

## 🎨 **Static Files Connection**

```
landing.html
    ↓
{% load static %}
    ↓
{% static 'css/landing.css' %} ──→ static/css/landing.css
    ↓
{% static 'images/hero-shirt.png' %} ──→ static/images/hero-shirt.png
```

---

## 🔐 **Authentication Flow**

```
landing_page()
    ↓
Checks: request.user.is_authenticated
    ↓
    ├─ YES → redirect to dashboard
    │   ↓
    │   Checks: request.user.is_staff
    │   ↓
    │   ├─ YES (Admin) → /admin-dashboard/
    │   └─ NO (Customer) → /my-dashboard/
    │
    └─ NO → Show landing.html (homepage)
```

---

## 🚀 **Quick Reference**

| What User Sees | URL | View | Template |
|----------------|-----|------|----------|
| Homepage with products | `/` | `landing_page()` | `landing.html` |
| Sign in page | `/login/` | `user_login()` | `login.html` |
| Sign up page | `/register/` | `user_register()` | `register.html` |
| Customer dashboard | `/my-dashboard/` | `user_dashboard()` | `user_dashboard.html` |
| Admin dashboard | `/admin-dashboard/` | `admin_dashboard()` | `admin_dashboard.html` |

---

## ✅ **Everything is Connected!**

When you visit `http://127.0.0.1:8000/`:
1. Django receives the request
2. `mysite/urls.py` routes to chat app
3. `chat/urls/urls.py` matches `/` to `landing_page()`
4. `account_login.py` renders `landing.html`
5. Browser displays your beautiful new homepage! 🎉
