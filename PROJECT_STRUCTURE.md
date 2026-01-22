# 📁 Project Structure

```
deliveryApp/
│
├── 📄 README.md                    # Κύρια τεκμηρίωση project
├── 📄 API_DOCUMENTATION.md         # Αναλυτική τεκμηρίωση API endpoints
├── 📄 USER_STORIES.md              # User stories & Sprint planning
├── 📄 SETUP_GUIDE.md               # Οδηγίες εγκατάστασης
├── 📄 DEPENDENCY_INJECTION.md      # Επεξήγηση DI στο Django
├── 📄 .gitignore                   # Git ignore rules
│
├── 📁 backend/                     # Django Backend
│   ├── 📄 manage.py                # Django management script
│   ├── 📄 requirements.txt         # Python dependencies
│   ├── 📄 .env.example             # Environment variables template
│   ├── 📄 .gitignore               # Backend-specific ignores
│   │
│   ├── 📁 delivery_project/        # Django project configuration
│   │   ├── __init__.py
│   │   ├── settings.py             # Django settings (DB, REST, JWT, CORS)
│   │   ├── urls.py                 # Main URL routing
│   │   ├── wsgi.py                 # WSGI configuration
│   │   └── asgi.py                 # ASGI configuration
│   │
│   ├── 📁 users/                   # User management & authentication
│   │   ├── __init__.py
│   │   ├── apps.py                 # App configuration
│   │   ├── models.py               # User, CustomerProfile, RestaurantProfile, DeliveryManProfile
│   │   ├── serializers.py          # Registration & User serializers
│   │   ├── views.py                # Registration & Profile views
│   │   ├── permissions.py          # Role-based permissions (RBAC)
│   │   ├── urls.py                 # Auth & profile endpoints
│   │   └── admin.py                # Django admin configuration
│   │
│   ├── 📁 restaurants/             # Restaurant & Menu management
│   │   ├── __init__.py
│   │   ├── apps.py
│   │   ├── models.py               # Category, Product, Review
│   │   ├── serializers.py          # Restaurant, Product, Review serializers
│   │   ├── views.py                # CRUD operations for menu & reviews
│   │   ├── urls.py                 # Restaurant endpoints
│   │   └── admin.py
│   │
│   ├── 📁 orders/                  # Order management
│   │   ├── __init__.py
│   │   ├── apps.py
│   │   ├── models.py               # Order, OrderItem
│   │   ├── serializers.py          # Order creation & serialization
│   │   ├── views.py                # Order CRUD, accept/decline, delivery
│   │   ├── urls.py                 # Order endpoints
│   │   └── admin.py
│   │
│   ├── 📁 payments/                # Payment processing
│   │   ├── __init__.py
│   │   ├── apps.py
│   │   ├── models.py               # PaymentMethod, Payment
│   │   ├── serializers.py          # Payment serializers
│   │   ├── views.py                # Payment method & transaction views
│   │   ├── urls.py                 # Payment endpoints
│   │   └── admin.py
│   │
│   └── 📁 support/                 # Customer support
│       ├── __init__.py
│       ├── apps.py
│       ├── models.py               # SupportTicket, TicketMessage
│       ├── serializers.py          # Ticket serializers
│       ├── views.py                # Ticket management & messaging
│       ├── urls.py                 # Support endpoints
│       └── admin.py
│
└── 📁 frontend/                    # React Frontend
    ├── 📄 package.json             # Node dependencies & scripts
    ├── 📄 .gitignore               # Frontend-specific ignores
    │
    ├── 📁 public/
    │   └── index.html              # HTML template
    │
    └── 📁 src/
        ├── 📄 index.js             # React entry point
        ├── 📄 index.css            # Global styles
        ├── 📄 App.js               # Main App component with routing
        ├── 📄 App.css              # App styles
        ├── 📄 api.js               # Axios configuration & interceptors
        ├── 📄 AuthContext.js       # Authentication context provider
        │
        └── 📁 pages/               # React pages/components
            ├── Login.js            # Login page
            ├── CustomerRegister.js # Customer registration
            ├── RestaurantRegister.js # Restaurant registration
            ├── DeliveryManRegister.js # DeliveryMan registration
            ├── CustomerDashboard.js # Customer interface
            ├── RestaurantDashboard.js # Restaurant interface
            ├── DeliveryManDashboard.js # DeliveryMan interface
            └── AdminDashboard.js   # Admin interface
```

---

## 🏗️ Architecture Layers

### Backend (3-Layer Architecture)

```
┌─────────────────────────────────────────┐
│         Controllers (views.py)           │  ← API Endpoints, Request Handling
├─────────────────────────────────────────┤
│    Business Logic (serializers.py,      │  ← Validation, Data Transformation
│         models.py methods)               │
├─────────────────────────────────────────┤
│      Data Layer (Django ORM)             │  ← Database Operations
├─────────────────────────────────────────┤
│      Database (PostgreSQL)               │  ← Data Storage
└─────────────────────────────────────────┘
```

### Frontend (Component-Based)

```
┌─────────────────────────────────────────┐
│           App.js (Routing)               │  ← Main Router
├─────────────────────────────────────────┤
│       AuthContext (State)                │  ← Authentication State
├─────────────────────────────────────────┤
│       Pages (Components)                 │  ← UI Components
├─────────────────────────────────────────┤
│       api.js (HTTP Client)               │  ← API Communication
└─────────────────────────────────────────┘
```

---

## 📊 Database Schema Overview

### Users App
- `users_user` - Main user table (custom)
- `users_customerprofile` - Customer details (1-to-1 with User)
- `users_restaurantprofile` - Restaurant details (1-to-1 with User)
- `users_deliverymanprofile` - DeliveryMan details (1-to-1 with User)

### Restaurants App
- `restaurants_category` - Food categories
- `restaurants_product` - Menu items (FK to RestaurantProfile)
- `restaurants_review` - Reviews (FK to RestaurantProfile, CustomerProfile)

### Orders App
- `orders_order` - Orders (FK to Customer, Restaurant, DeliveryMan)
- `orders_orderitem` - Order line items (FK to Order, Product)

### Payments App
- `payments_paymentmethod` - Saved payment methods (FK to Customer)
- `payments_payment` - Payment transactions (FK to Order)

### Support App
- `support_supportticket` - Support tickets (FK to User, Admin)
- `support_ticketmessage` - Ticket messages (FK to Ticket, User)

---

## 🔄 Data Flow Example: Place Order

```
1. Customer (Frontend)
   │
   ├─► POST /api/orders/create/
   │   { restaurant: 1, items: [...], tip: 2.50 }
   │
2. OrderCreateSerializer (Backend)
   │
   ├─► Validate data
   ├─► Create Order object
   ├─► Create OrderItem objects
   ├─► Calculate totals
   │
3. Django ORM
   │
   ├─► INSERT INTO orders_order
   ├─► INSERT INTO orders_orderitem
   │
4. Database (PostgreSQL)
   │
   └─► Data persisted
   
5. Response to Frontend
   │
   └─► { id: 42, status: "PENDING", total: 30.00, ... }
```

---

## 🛣️ API Routing Structure

### Base URL: `http://localhost:8000/api`

```
/users/
├── login/                      POST   - Login
├── token/refresh/              POST   - Refresh JWT
├── register/
│   ├── customer/              POST   - Register customer
│   ├── restaurant/            POST   - Register restaurant
│   └── deliveryman/           POST   - Register deliveryman
└── profile/                   GET    - Get profile
    ├── customer/              PATCH  - Update customer profile
    ├── restaurant/            PATCH  - Update restaurant profile
    └── deliveryman/           PATCH  - Update deliveryman profile

/restaurants/
├── /                          GET    - List restaurants
├── {id}/                      GET    - Restaurant details
├── categories/                GET    - List categories
├── products/                  GET    - List products
│   └── my/                    GET    - My products (restaurant)
│       ├── create/            POST   - Add product
│       ├── {id}/update/       PATCH  - Update product
│       └── {id}/delete/       DELETE - Delete product
└── reviews/
    ├── /                      GET    - List reviews
    ├── create/                POST   - Create review (customer)
    └── {id}/reply/            POST   - Reply to review (restaurant)

/orders/
├── create/                    POST   - Create order (customer)
├── my-orders/                 GET    - My orders (customer)
├── {id}/                      GET    - Order details
├── restaurant/
│   ├── orders/                GET    - Restaurant orders
│   ├── {id}/accept/           POST   - Accept order
│   ├── {id}/decline/          POST   - Decline order
│   └── {id}/status/           PATCH  - Update status
└── delivery/
    ├── available/             GET    - Available deliveries
    ├── my-orders/             GET    - My deliveries
    ├── {id}/accept/           POST   - Accept delivery
    └── {id}/complete/         POST   - Complete delivery

/payments/
├── methods/                   GET    - List payment methods
│   ├── create/                POST   - Add payment method
│   ├── {id}/delete/           DELETE - Delete method
│   └── {id}/set-default/      PATCH  - Set default
├── create/                    POST   - Create payment
└── {id}/                      GET    - Payment details

/support/
├── tickets/                   GET    - My tickets
│   ├── create/                POST   - Create ticket
│   ├── {id}/                  GET    - Ticket details
│   └── {id}/messages/         POST   - Add message
└── admin/
    ├── tickets/               GET    - All tickets
    ├── {id}/status/           PATCH  - Update status
    └── {id}/assign/           PATCH  - Assign to me
```

---

## 🎨 Frontend Component Hierarchy

```
App
├── AuthProvider (Context)
│   └── Router
│       ├── Login
│       ├── CustomerRegister
│       ├── RestaurantRegister
│       ├── DeliveryManRegister
│       ├── ProtectedRoute
│       │   ├── CustomerDashboard
│       │   │   ├── Navbar
│       │   │   └── CustomerHome
│       │   │       ├── RestaurantList
│       │   │       └── OrderList
│       │   ├── RestaurantDashboard
│       │   │   ├── Navbar
│       │   │   └── RestaurantHome
│       │   │       ├── OrderList
│       │   │       └── MenuManagement
│       │   ├── DeliveryManDashboard
│       │   │   ├── Navbar
│       │   │   └── DeliveryManHome
│       │   │       ├── AvailableDeliveries
│       │   │       └── MyDeliveries
│       │   └── AdminDashboard
│       │       ├── Navbar
│       │       └── AdminHome
│       │           └── TicketList
```

---

## 🔐 Authentication Flow

```
1. User Login
   ├─► POST /api/users/login/
   └─► Response: { access, refresh, user }

2. Store Tokens
   ├─► localStorage.setItem('access_token', access)
   ├─► localStorage.setItem('refresh_token', refresh)
   └─► localStorage.setItem('user', JSON.stringify(user))

3. Authenticated Requests
   ├─► axios interceptor adds: Authorization: Bearer {access_token}
   └─► Backend validates JWT

4. Token Refresh (on 401)
   ├─► POST /api/users/token/refresh/ { refresh }
   ├─► Get new access token
   ├─► Retry original request
   └─► If refresh fails → Logout

5. Logout
   ├─► Clear localStorage
   └─► Redirect to /login
```

---

## 📈 Technology Stack Summary

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Frontend** | React 18.3.1 | SPA framework |
| | React Router 6 | Client-side routing |
| | Axios | HTTP client |
| | Context API | State management |
| **Backend** | Django 5.0.1 | Web framework |
| | DRF 3.14.0 | REST API |
| | SimpleJWT | JWT authentication |
| | CORS Headers | Cross-origin support |
| **Database** | PostgreSQL 14+ | Relational database |
| | Django ORM | Object-relational mapping |
| **Security** | JWT Tokens | Stateless auth |
| | RBAC | Role-based access |
| | Password Validators | Secure passwords |

---

## 🚀 Deployment Checklist (Future)

### Backend
- [ ] `DEBUG=False`
- [ ] Strong `SECRET_KEY`
- [ ] Update `ALLOWED_HOSTS`
- [ ] Setup HTTPS
- [ ] Static files with WhiteNoise/CDN
- [ ] Gunicorn + Nginx
- [ ] PostgreSQL production setup
- [ ] Environment variables (not .env)
- [ ] Database backups
- [ ] Logging & monitoring

### Frontend
- [ ] `npm run build`
- [ ] Update API_URL to production
- [ ] Serve with Nginx
- [ ] Enable gzip compression
- [ ] Setup CDN (optional)
- [ ] HTTPS certificate
- [ ] Environment-based config

### Security
- [ ] SQL injection protection (ORM handles)
- [ ] XSS protection (React handles)
- [ ] CSRF tokens (Django handles)
- [ ] Rate limiting
- [ ] Input validation
- [ ] Secrets management

---

## 📝 File Naming Conventions

- **Python**: `snake_case.py`
- **JavaScript**: `PascalCase.js` (components), `camelCase.js` (utilities)
- **CSS**: `kebab-case.css` or `PascalCase.css` (component styles)
- **Models**: Singular nouns (`User`, `Order`, `Product`)
- **URLs**: Lowercase with dashes (`/api/my-orders/`)

---

## 🎯 Next Steps for Development

1. ✅ Complete basic CRUD operations
2. ⏳ Add real-time notifications (WebSockets)
3. ⏳ Integrate payment gateway (Stripe/PayPal)
4. ⏳ Add Google Maps for delivery tracking
5. ⏳ Implement email notifications
6. ⏳ Add advanced filtering & search
7. ⏳ Write integration tests
8. ⏳ Performance optimization
9. ⏳ Mobile responsive design improvements
10. ⏳ PWA support

---

**Created for**: Ειδικά Θέματα Τεχνολογίας Λογισμικού (2025-26)  
**Institution**: ΠΑΔΑ - Τμήμα Μηχανικών Πληροφορικής και Υπολογιστών
