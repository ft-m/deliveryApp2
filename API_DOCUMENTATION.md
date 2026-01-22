# API Documentation

## Base URL
```
http://localhost:8000/api
```

## Authentication

Όλα τα protected endpoints απαιτούν JWT token στο header:
```
Authorization: Bearer <access_token>
```

---

## 🔐 Authentication Endpoints

### Login
```http
POST /users/login/
Content-Type: application/json

{
  "username": "string",
  "password": "string"
}
```

**Response (200 OK):**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user": {
    "id": 1,
    "username": "customer1",
    "email": "customer@example.com",
    "role": "CUSTOMER",
    "customer_profile": {
      "address": "123 Main St",
      "doorbell": "2A"
    }
  }
}
```

### Register Customer
```http
POST /users/register/customer/
Content-Type: application/json

{
  "username": "customer1",
  "email": "customer@example.com",
  "password": "SecurePass123!",
  "password2": "SecurePass123!",
  "phone_number": "+30 6912345678",
  "address": "123 Main St, Athens",
  "doorbell": "2A"
}
```

### Register Restaurant
```http
POST /users/register/restaurant/
Content-Type: application/json

{
  "username": "restaurant1",
  "email": "restaurant@example.com",
  "password": "SecurePass123!",
  "password2": "SecurePass123!",
  "phone_number": "+30 2101234567",
  "name": "Taverna Athena",
  "location": "Plaka, Athens"
}
```

### Register DeliveryMan
```http
POST /users/register/deliveryman/
Content-Type: application/json

{
  "username": "deliveryman1",
  "email": "delivery@example.com",
  "password": "SecurePass123!",
  "password2": "SecurePass123!",
  "phone_number": "+30 6987654321",
  "vehicle_type": "Motorcycle"
}
```

### Refresh Token
```http
POST /users/token/refresh/
Content-Type: application/json

{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

---

## 🍽️ Restaurant Endpoints

### List Restaurants
```http
GET /restaurants/
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "name": "Taverna Athena",
    "location": "Plaka, Athens",
    "description": "Traditional Greek cuisine",
    "image": null,
    "is_active": true,
    "average_rating": 4.5,
    "total_reviews": 24
  }
]
```

### Get Restaurant Details
```http
GET /restaurants/{id}/
```

**Response includes menu items**

### List Products
```http
GET /restaurants/products/?restaurant={restaurant_id}
```

### My Products (Restaurant Only)
```http
GET /restaurants/products/my/
Authorization: Bearer <token>
```

### Create Product (Restaurant Only)
```http
POST /restaurants/products/create/
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "Moussaka",
  "description": "Traditional Greek dish",
  "price": "12.50",
  "category": 1,
  "is_available": true
}
```

### Update Product (Restaurant Only)
```http
PATCH /restaurants/products/{id}/update/
Authorization: Bearer <token>
Content-Type: application/json

{
  "price": "13.00",
  "is_available": false
}
```

---

## 📦 Order Endpoints

### Create Order (Customer Only)
```http
POST /orders/create/
Authorization: Bearer <token>
Content-Type: application/json

{
  "restaurant": 1,
  "delivery_address": "123 Main St, Apt 2A",
  "delivery_instructions": "Ring doorbell twice",
  "tip": "2.50",
  "items": [
    {
      "product": 1,
      "quantity": 2,
      "special_instructions": "No onions"
    },
    {
      "product": 3,
      "quantity": 1
    }
  ]
}
```

**Response (201 Created):**
```json
{
  "id": 42,
  "customer": 1,
  "customer_username": "customer1",
  "restaurant": 1,
  "restaurant_name": "Taverna Athena",
  "delivery_man": null,
  "delivery_man_username": null,
  "status": "PENDING",
  "delivery_address": "123 Main St, Apt 2A",
  "delivery_instructions": "Ring doorbell twice",
  "subtotal": "25.00",
  "delivery_fee": "2.50",
  "tip": "2.50",
  "total": "30.00",
  "items": [
    {
      "id": 1,
      "product": 1,
      "product_name": "Moussaka",
      "quantity": 2,
      "price": "12.50",
      "special_instructions": "No onions",
      "subtotal": "25.00"
    }
  ],
  "created_at": "2026-01-20T14:30:00Z"
}
```

### My Orders (Customer)
```http
GET /orders/my-orders/
Authorization: Bearer <token>
```

### Restaurant Orders
```http
GET /orders/restaurant/orders/?status=PENDING
Authorization: Bearer <token>
```

### Accept Order (Restaurant)
```http
POST /orders/restaurant/{id}/accept/
Authorization: Bearer <token>
```

### Decline Order (Restaurant)
```http
POST /orders/restaurant/{id}/decline/
Authorization: Bearer <token>
```

### Update Order Status (Restaurant)
```http
PATCH /orders/restaurant/{id}/status/
Authorization: Bearer <token>
Content-Type: application/json

{
  "status": "PREPARING"
}
```

**Valid status transitions:**
- PENDING → ACCEPTED
- ACCEPTED → PREPARING
- PREPARING → READY
- READY → PICKED_UP (by delivery man)
- PICKED_UP → DELIVERED (by delivery man)

### Available Deliveries (DeliveryMan)
```http
GET /orders/delivery/available/
Authorization: Bearer <token>
```

### My Deliveries (DeliveryMan)
```http
GET /orders/delivery/my-orders/
Authorization: Bearer <token>
```

### Accept Delivery (DeliveryMan)
```http
POST /orders/delivery/{id}/accept/
Authorization: Bearer <token>
```

### Complete Delivery (DeliveryMan)
```http
POST /orders/delivery/{id}/complete/
Authorization: Bearer <token>
```

---

## 💳 Payment Endpoints

### List Payment Methods (Customer)
```http
GET /payments/methods/
Authorization: Bearer <token>
```

### Add Payment Method (Customer)
```http
POST /payments/methods/create/
Authorization: Bearer <token>
Content-Type: application/json

{
  "payment_type": "CARD",
  "card_number": "4111111111111111",
  "card_brand": "Visa",
  "is_default": true
}
```

### Delete Payment Method
```http
DELETE /payments/methods/{id}/delete/
Authorization: Bearer <token>
```

### Create Payment
```http
POST /payments/create/
Authorization: Bearer <token>
Content-Type: application/json

{
  "order": 42,
  "payment_method": 1
}
```

---

## 🎯 Review Endpoints

### List Reviews
```http
GET /restaurants/reviews/?restaurant={id}
```

### Create Review (Customer Only)
```http
POST /restaurants/reviews/create/
Authorization: Bearer <token>
Content-Type: application/json

{
  "restaurant": 1,
  "order": 42,
  "rating": 5,
  "comment": "Excellent food and fast delivery!"
}
```

### Reply to Review (Restaurant Only)
```http
POST /restaurants/reviews/{id}/reply/
Authorization: Bearer <token>
Content-Type: application/json

{
  "restaurant_reply": "Thank you for your feedback!"
}
```

---

## 🎫 Support Endpoints

### My Tickets
```http
GET /support/tickets/
Authorization: Bearer <token>
```

### Create Ticket
```http
POST /support/tickets/create/
Authorization: Bearer <token>
Content-Type: application/json

{
  "order": 42,
  "subject": "Order never arrived",
  "description": "I waited for 2 hours but the order never came"
}
```

### Add Message to Ticket
```http
POST /support/tickets/{id}/messages/
Authorization: Bearer <token>
Content-Type: application/json

{
  "message": "Can you please help me with this issue?"
}
```

### All Tickets (Admin Only)
```http
GET /support/admin/tickets/?status=OPEN
Authorization: Bearer <token>
```

### Assign Ticket (Admin Only)
```http
PATCH /support/admin/tickets/{id}/assign/
Authorization: Bearer <token>
```

### Update Ticket Status (Admin Only)
```http
PATCH /support/admin/tickets/{id}/status/
Authorization: Bearer <token>
Content-Type: application/json

{
  "status": "RESOLVED"
}
```

---

## 📊 Status Codes

- `200 OK` - Request successful
- `201 Created` - Resource created
- `204 No Content` - Deleted successfully
- `400 Bad Request` - Validation error
- `401 Unauthorized` - Missing or invalid token
- `403 Forbidden` - Insufficient permissions
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

---

## 🔑 Role-Based Permissions

| Endpoint | Customer | Restaurant | DeliveryMan | Admin |
|----------|----------|------------|-------------|-------|
| Create Order | ✅ | ❌ | ❌ | ❌ |
| Manage Menu | ❌ | ✅ | ❌ | ❌ |
| Accept/Decline Order | ❌ | ✅ | ❌ | ❌ |
| Accept Delivery | ❌ | ❌ | ✅ | ❌ |
| View All Tickets | ❌ | ❌ | ❌ | ✅ |
| Create Review | ✅ | ❌ | ❌ | ❌ |
| Reply to Review | ❌ | ✅ | ❌ | ❌ |
