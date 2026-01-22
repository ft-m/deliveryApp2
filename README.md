# Food Delivery Application

Εφαρμογή παράδοσης φαγητού με Django (Backend) και React (Frontend) για το μάθημα Ειδικά Θέματα Τεχνολογίας Λογισμικού.

## 📋 Περιγραφή

Το έργο αποτελεί μια πλήρη CRUD εφαρμογή τριών επιπέδων (frontend, business logic, database) που υλοποιεί σύστημα παράδοσης φαγητού με τέσσερις ρόλους χρηστών:

- **Customer (Πελάτης)**: Παραγγέλλει φαγητό, βλέπει καταστήματα, παρακολουθεί παραγγελίες
- **Restaurant (Εστιατόριο)**: Διαχειρίζεται μενού, αποδέχεται/απορρίπτει παραγγελίες
- **DeliveryMan (Διανομέας)**: Αποδέχεται και ολοκληρώνει παραδόσεις
- **Admin (Διαχειριστής)**: Διαχειρίζεται customer support tickets

## 🏗️ Αρχιτεκτονική

### Backend (Django)
- **Framework**: Django 5.0.1 + Django REST Framework
- **Database**: PostgreSQL (σχεσιακή βάση)
- **ORM**: Django ORM
- **Authentication**: JWT με SimpleJWT
- **API**: RESTful API με role-based access control

### Frontend (React)
- **Framework**: React 18.3.1
- **Routing**: React Router v6
- **HTTP Client**: Axios
- **State Management**: Context API

### Δομή Project
```
deliveryApp/
├── backend/
│   ├── delivery_project/     # Django settings & configuration
│   ├── users/                # User management & authentication
│   ├── restaurants/          # Restaurants, products, reviews
│   ├── orders/               # Order management
│   ├── payments/             # Payment methods & transactions
│   ├── support/              # Customer support tickets
│   └── manage.py
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── pages/            # React pages by role
│   │   ├── api.js            # Axios configuration
│   │   ├── AuthContext.js    # Authentication context
│   │   └── App.js
│   └── package.json
└── README.md
```

## 📦 Models & Database Schema

### Users App
- **User**: Custom user model με role (CUSTOMER, RESTAURANT, DELIVERYMAN, ADMIN)
- **CustomerProfile**: address, doorbell
- **RestaurantProfile**: name, location, description, image
- **DeliveryManProfile**: vehicle_type, status

### Restaurants App
- **Category**: Κατηγορίες φαγητού
- **Product**: Προϊόντα/menu items
- **Review**: Αξιολογήσεις εστιατορίων

### Orders App
- **Order**: Παραγγελίες με status tracking
- **OrderItem**: Είδη παραγγελίας

### Payments App
- **PaymentMethod**: Αποθηκευμένες μέθοδοι πληρωμής
- **Payment**: Συναλλαγές

### Support App
- **SupportTicket**: Tickets υποστήριξης
- **TicketMessage**: Μηνύματα σε tickets

## 🚀 Εγκατάσταση & Εκτέλεση

### Προαπαιτούμενα
- Python 3.10+
- Node.js 18+
- PostgreSQL 14+

### Backend Setup

1. **Δημιουργία Virtual Environment**
```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate
```

2. **Εγκατάσταση Dependencies**
```powershell
pip install -r requirements.txt
```

3. **Ρύθμιση Database**
Δημιουργήστε PostgreSQL database:
```sql
CREATE DATABASE delivery_app;
```

4. **Environment Variables**
Δημιουργήστε `.env` στο `backend/`:
```
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=delivery_app
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432
```

5. **Migrations**
```powershell
python manage.py makemigrations
python manage.py migrate
```

6. **Create Superuser (Admin)**
```powershell
python manage.py createsuperuser
```

7. **Εκτέλεση Server**
```powershell
python manage.py runserver
```

Backend θα τρέχει στο `http://localhost:8000`

### Frontend Setup

1. **Εγκατάσταση Dependencies**
```powershell
cd frontend
npm install
```

2. **Εκτέλεση Development Server**
```powershell
npm start
```

Frontend θα τρέχει στο `http://localhost:3000`

## 🔐 API Endpoints

### Authentication
- `POST /api/users/login/` - Login (επιστρέφει JWT tokens)
- `POST /api/users/token/refresh/` - Refresh access token
- `POST /api/users/register/customer/` - Εγγραφή πελάτη
- `POST /api/users/register/restaurant/` - Εγγραφή εστιατορίου
- `POST /api/users/register/deliveryman/` - Εγγραφή διανομέα

### Restaurants
- `GET /api/restaurants/` - Λίστα εστιατορίων
- `GET /api/restaurants/{id}/` - Λεπτομέρειες εστιατορίου με μενού
- `GET /api/restaurants/products/` - Λίστα προϊόντων
- `POST /api/restaurants/products/create/` - Δημιουργία προϊόντος (Restaurant only)
- `PATCH /api/restaurants/products/{id}/update/` - Ενημέρωση προϊόντος

### Orders
- `POST /api/orders/create/` - Δημιουργία παραγγελίας (Customer)
- `GET /api/orders/my-orders/` - Παραγγελίες πελάτη
- `GET /api/orders/restaurant/orders/` - Παραγγελίες εστιατορίου
- `POST /api/orders/restaurant/{id}/accept/` - Αποδοχή παραγγελίας
- `POST /api/orders/restaurant/{id}/decline/` - Απόρριψη παραγγελίας
- `GET /api/orders/delivery/available/` - Διαθέσιμες παραδόσεις
- `POST /api/orders/delivery/{id}/accept/` - Αποδοχή παράδοσης
- `POST /api/orders/delivery/{id}/complete/` - Ολοκλήρωση παράδοσης

### Payments
- `GET /api/payments/methods/` - Λίστα μεθόδων πληρωμής
- `POST /api/payments/methods/create/` - Προσθήκη μεθόδου πληρωμής
- `POST /api/payments/create/` - Δημιουργία πληρωμής

### Support
- `GET /api/support/tickets/` - Τα tickets μου
- `POST /api/support/tickets/create/` - Δημιουργία ticket
- `POST /api/support/tickets/{id}/messages/` - Προσθήκη μηνύματος
- `GET /api/support/admin/tickets/` - Όλα τα tickets (Admin)
- `PATCH /api/support/admin/tickets/{id}/status/` - Ενημέρωση status

## 👥 User Stories & Functionality

### Customer
- ✅ Εγγραφή με username, email, password, διεύθυνση, τηλέφωνο
- ✅ Login/Logout
- ✅ Προβολή εστιατορίων
- ✅ Δημιουργία παραγγελίας
- ✅ Παρακολούθηση παραγγελιών
- ✅ Διαχείριση μεθόδων πληρωμής
- ✅ Αξιολόγηση εστιατορίων
- ✅ Customer support

### Restaurant
- ✅ Εγγραφή με όνομα, τοποθεσία, email, τηλέφωνο
- ✅ Login/Logout
- ✅ Αποδοχή/Απόρριψη παραγγελιών
- ✅ Διαχείριση μενού (προσθήκη, αφαίρεση, επεξεργασία προϊόντων)
- ✅ Ενημέρωση διαθεσιμότητας προϊόντων
- ✅ Ενημέρωση status παραγγελίας
- ✅ Απάντηση σε reviews

### DeliveryMan
- ✅ Εγγραφή/Login
- ✅ Προβολή διαθέσιμων παραδόσεων
- ✅ Αποδοχή παράδοσης
- ✅ Ολοκλήρωση παράδοσης
- ✅ Παρακολούθηση ενεργών παραδόσεων

### Admin
- ✅ Login
- ✅ Προβολή support tickets
- ✅ Ανάθεση tickets
- ✅ Ενημέρωση status tickets
- ✅ Επικοινωνία με πελάτες

## 🔒 Security & Authentication

- **JWT Tokens**: Access token (5 hours) & Refresh token (1 day)
- **Role-Based Access Control (RBAC)**: Custom permissions ανά endpoint
- **Password Validation**: Django built-in validators
- **CORS**: Configured για localhost:3000

## 🧪 Testing

Για integration testing μπορείτε να χρησιμοποιήσετε:
- **Postman**: Για API testing
- **Django Admin**: `http://localhost:8000/admin/`
- **React Testing Library**: Για frontend tests

## 📊 Agile Methodology

Το project ακολουθεί agile ανάπτυξη:
- **User Stories**: Οι απαιτήσεις είναι σε μορφή user stories
- **Product Backlog**: Διαχείριση με Trello/Jira/Azure DevOps
- **Sprints**: 15-ημερα sprints
- **Version Control**: Git με GitHub/GitLab

## 🛠️ Technologies Used

**Backend:**
- Django 5.0.1
- Django REST Framework 3.14.0
- SimpleJWT 5.3.1
- PostgreSQL (psycopg2)
- Python-dotenv

**Frontend:**
- React 18.3.1
- React Router DOM 6.21.2
- Axios 1.6.5

## 📝 Επόμενα Βήματα / Future Features

- [ ] Real-time order tracking με WebSockets
- [ ] Integration με πραγματική πύλη πληρωμών (Stripe/PayPal)
- [ ] Γεωγραφική εντοπισμός με Google Maps API
- [ ] Push notifications
- [ ] Advanced filtering & search
- [ ] Multi-language support
- [ ] Mobile app (React Native)

## 👨‍💻 Development

**Git Workflow:**
```powershell
git init
git add .
git commit -m "Initial commit"
git remote add origin <your-repo-url>
git push -u origin main
```

## 📄 License

This project is developed for educational purposes.

## 👥 Contributors

[Προσθέστε τα μέλη της ομάδας σας]

---

**Ημερομηνία Παράδοσης**: Τέλος Εξεταστικής  
**Μάθημα**: Ειδικά Θέματα Τεχνολογίας Λογισμικού (2025-26)  
**Πανεπιστήμιο**: ΠΑΔΑ - Τμήμα Μηχανικών Πληροφορικής και Υπολογιστών
