# 🚀 Setup Guide - Food Delivery Application

## Προαπαιτούμενα

Πριν ξεκινήσετε, βεβαιωθείτε ότι έχετε εγκατεστημένα:

- **Python 3.10 ή νεότερη** ([Download](https://www.python.org/downloads/))
- **Node.js 18 ή νεότερη** ([Download](https://nodejs.org/))
- **PostgreSQL 14 ή νεότερη** ([Download](https://www.postgresql.org/download/))
- **Git** ([Download](https://git-scm.com/downloads))

---

## 📥 Βήμα 1: Αποθήκευση του Project

### Επιλογή Α: Ανέβασμα στο GitHub (Συνιστώμενο)

1. **Δημιουργία Repository στο GitHub:**
   - Πηγαίνετε στο [github.com](https://github.com)
   - Κάντε Sign Up (αν δεν έχετε λογαριασμό)
   - Πατήστε το `+` → "New repository"
   - Δώστε όνομα: `deliveryApp`
   - Αντιγράψτε το URL που εμφανίζεται (π.χ. `https://github.com/YourUsername/deliveryApp.git`)

2. **Push το project στο GitHub:**
   ```powershell
   cd f:\AΣχολη\ειδικαθεματα\deliveryApp
   
   git init
   git add .
   git commit -m "Initial commit: Food Delivery Application"
   git remote add origin https://github.com/YourUsername/deliveryApp.git
   git branch -M main
   git push -u origin main
   ```

3. **Clone το repository:**
   ```powershell
   git clone https://github.com/YourUsername/deliveryApp.git
   cd deliveryApp
   ```

### Επιλογή Β: Τοπική χρήση (χωρίς GitHub)

Αν δεν θέλετε να χρησιμοποιήσετε GitHub, απλά:
```powershell
cd f:\AΣχολη\ειδικαθεματα\deliveryApp
git init
git add .
git commit -m "Initial commit"
```

---

## 🗄️ Βήμα 2: Εγκατάσταση PostgreSQL

### Windows

1. Κατεβάστε το PostgreSQL installer από [postgresql.org](https://www.postgresql.org/download/windows/)
2. Εγκαταστήστε με default settings
3. Θυμηθείτε τον κωδικό για τον χρήστη `postgres`
4. Προσθέστε το PostgreSQL στο PATH:
   - `C:\Program Files\PostgreSQL\15\bin`

### Δημιουργία Database

Ανοίξτε `psql` ή `pgAdmin` και εκτελέστε:

```sql
CREATE DATABASE delivery_app;
```

Ή από command line:

```powershell
psql -U postgres
CREATE DATABASE delivery_app;
\q
```

---

## 🐍 Βήμα 3: Backend Setup (Django)

### 3.1 Δημιουργία Virtual Environment

```powershell
cd backend
python -m venv venv
```

### 3.2 Ενεργοποίηση Virtual Environment

**Windows PowerShell:**
```powershell
.\venv\Scripts\Activate
```

**Windows CMD:**
```cmd
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 3.3 Εγκατάσταση Python Dependencies

```powershell
pip install -r requirements.txt
```

Αυτό θα εγκαταστήσει:
- Django 5.0.1
- Django REST Framework
- SimpleJWT (για authentication)
- psycopg2 (PostgreSQL adapter)
- django-cors-headers
- python-dotenv
- Pillow (για images)

### 3.4 Δημιουργία .env File

Δημιουργήστε αρχείο `.env` στον φάκελο `backend/`:

```env
SECRET_KEY=django-insecure-your-secret-key-here-change-this
DEBUG=True
DB_NAME=delivery_app
DB_USER=postgres
DB_PASSWORD=your-postgres-password
DB_HOST=localhost
DB_PORT=5432
```

**⚠️ Σημαντικό:**
- Αλλάξτε το `DB_PASSWORD` με τον δικό σας κωδικό PostgreSQL
- Για production, δημιουργήστε ασφαλές `SECRET_KEY`:
  ```python
  python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
  ```

### 3.5 Εκτέλεση Migrations

```powershell
python manage.py makemigrations
python manage.py migrate
```

Αυτό δημιουργεί όλους τους πίνακες στη βάση δεδομένων.

### 3.6 Δημιουργία Superuser (Admin)

```powershell
python manage.py createsuperuser
```

Θα σας ζητηθεί:
- Username
- Email
- Password

**Σημείωση:** Για να έχετε ADMIN ρόλο στην εφαρμογή:

```powershell
python manage.py shell
```

Στο Python shell:
```python
from users.models import User
admin = User.objects.get(username='your-admin-username')
admin.role = 'ADMIN'
admin.save()
exit()
```

### 3.7 (Προαιρετικό) Δημιουργία Test Data

Μπορείτε να δημιουργήσετε test δεδομένα μέσω Django Admin:

```powershell
python manage.py runserver
```

Πηγαίνετε στο `http://localhost:8000/admin/` και δημιουργήστε:
- Categories (π.χ. Pizza, Burgers, Salads)
- Test users (customers, restaurants, delivery men)

### 3.8 Εκτέλεση Django Development Server

```powershell
python manage.py runserver
```

✅ **Backend running at:** `http://localhost:8000`

---

## ⚛️ Βήμα 4: Frontend Setup (React)

Ανοίξτε **νέο terminal** (αφήστε το backend να τρέχει):

### 4.1 Εγκατάσταση Node Dependencies

```powershell
cd frontend
npm install
```

Αυτό εγκαθιστά:
- React 18.3.1
- React Router DOM
- Axios (για HTTP requests)
- Testing libraries

### 4.2 Εκτέλεση React Development Server

```powershell
npm start
```

Αυτό θα ανοίξει αυτόματα το browser στο `http://localhost:3000`

✅ **Frontend running at:** `http://localhost:3000`

---

## 🧪 Βήμα 5: Verification & Testing

### Έλεγχος Backend

1. Πηγαίνετε στο `http://localhost:8000/admin/`
2. Συνδεθείτε με τον superuser που δημιουργήσατε
3. Δοκιμάστε να δημιουργήσετε test data

### Έλεγχος API

Χρησιμοποιήστε το Postman ή curl:

```powershell
# Test login endpoint
curl -X POST http://localhost:8000/api/users/login/ `
  -H "Content-Type: application/json" `
  -d '{"username":"test","password":"test123"}'
```

### Έλεγχος Frontend

1. Πηγαίνετε στο `http://localhost:3000`
2. Θα δείτε τη σελίδα Login
3. Κάντε κλικ στα links εγγραφής για να δοκιμάσετε

---

## 📝 Βήμα 6: Δημιουργία Test Users

### Μέσω Frontend UI

1. Πηγαίνετε στο `http://localhost:3000/register/customer`
2. Συμπληρώστε τη φόρμα
3. Κάντε το ίδιο για `/register/restaurant` και `/register/deliveryman`

### Μέσω Django Admin

1. `http://localhost:8000/admin/users/user/`
2. Add user
3. Επιλέξτε role (CUSTOMER, RESTAURANT, DELIVERYMAN, ADMIN)
4. Δημιουργήστε το αντίστοιχο profile

### Μέσω Django Shell

```powershell
python manage.py shell
```

```python
from users.models import User, CustomerProfile, RestaurantProfile
from django.contrib.auth.hashers import make_password

# Create customer
customer = User.objects.create(
    username='customer1',
    email='customer@test.com',
    password=make_password('test123'),
    role='CUSTOMER',
    phone_number='1234567890'
)
CustomerProfile.objects.create(
    user=customer,
    address='123 Test St',
    doorbell='2A'
)

# Create restaurant
restaurant_user = User.objects.create(
    username='restaurant1',
    email='restaurant@test.com',
    password=make_password('test123'),
    role='RESTAURANT',
    phone_number='0987654321'
)
RestaurantProfile.objects.create(
    user=restaurant_user,
    name='Test Taverna',
    location='Athens, Greece'
)

exit()
```

---

## 🎯 Βήμα 7: Πρώτο Test Workflow

### 1. Δημιουργία Restaurant & Products

1. Login ως Restaurant
2. Πηγαίνετε στο dashboard
3. Προσθέστε products (π.χ. "Moussaka - €12.50")

### 2. Customer Order

1. Logout και κάντε login ως Customer
2. Δείτε τα restaurants
3. Επιλέξτε ένα restaurant
4. Δημιουργήστε παραγγελία

### 3. Restaurant Accept Order

1. Login ως Restaurant
2. Δείτε την παραγγελία (status: PENDING)
3. Αποδεχτείτε την παραγγελία
4. Ενημερώστε status: PREPARING → READY

### 4. Delivery

1. Login ως DeliveryMan
2. Δείτε διαθέσιμες παραδόσεις
3. Αποδεχτείτε μια παράδοση
4. Ολοκληρώστε την παράδοση

---

## 🐛 Troubleshooting

### Backend Issues

**Problem:** `ModuleNotFoundError: No module named 'django'`
```powershell
# Βεβαιωθείτε ότι το venv είναι ενεργό
.\venv\Scripts\Activate
pip install -r requirements.txt
```

**Problem:** `FATAL: password authentication failed for user "postgres"`
```
# Ελέγξτε το .env file
# Βεβαιωθείτε ότι το password είναι σωστό
```

**Problem:** `django.db.utils.OperationalError: could not connect to server`
```
# Βεβαιωθείτε ότι το PostgreSQL τρέχει
# Windows: Services → PostgreSQL
# Ή: pg_ctl -D "C:\Program Files\PostgreSQL\15\data" start
```

### Frontend Issues

**Problem:** `npm ERR! code ENOENT`
```powershell
# Διαγράψτε node_modules και package-lock.json
rm -r node_modules
rm package-lock.json
npm install
```

**Problem:** `Cannot connect to backend`
```
# Βεβαιωθείτε ότι το Django backend τρέχει στο port 8000
# Ελέγξτε το proxy setting στο package.json
```

**Problem:** Port already in use
```powershell
# Για port 3000 (React):
# Βρείτε την process: netstat -ano | findstr :3000
# Kill process: taskkill /PID <pid> /F

# Ή αλλάξτε port:
$env:PORT=3001; npm start
```

### Database Issues

**Problem:** Tables don't exist
```powershell
python manage.py makemigrations
python manage.py migrate
```

**Problem:** Need to reset database
```powershell
python manage.py flush  # Διαγράφει όλα τα data
# ή
# DROP DATABASE delivery_app; CREATE DATABASE delivery_app;
python manage.py migrate
```

---

## 🔧 Development Tools

### Recommended VS Code Extensions

- Python
- Pylance
- Django
- ES7+ React/Redux/React-Native snippets
- Prettier - Code formatter
- ESLint

### Database Tools

- **pgAdmin 4** (GUI για PostgreSQL)
- **DBeaver** (Universal database tool)

### API Testing

- **Postman** (Recommended)
- **Thunder Client** (VS Code extension)
- **curl** (Command line)

---

## 📦 Production Deployment (Future)

### Backend (Django)

1. Set `DEBUG=False` στο `.env`
2. Generate secure `SECRET_KEY`
3. Update `ALLOWED_HOSTS`
4. Setup production database
5. Collect static files: `python manage.py collectstatic`
6. Use Gunicorn/uWSGI
7. Setup Nginx reverse proxy

### Frontend (React)

1. Build production: `npm run build`
2. Serve static files με Nginx
3. Update API_URL to production backend

### Database

1. Setup PostgreSQL production server
2. Enable SSL connections
3. Regular backups
4. Monitor performance

---

## 📚 Χρήσιμα Commands

### Django

```powershell
# Start server
python manage.py runserver

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Django shell
python manage.py shell

# Show all users
python manage.py shell -c "from users.models import User; print(User.objects.all())"
```

### React

```powershell
# Start dev server
npm start

# Build for production
npm run build

# Run tests
npm test

# Install new package
npm install <package-name>
```

### Git

```powershell
# Check status
git status

# Add files
git add .

# Commit
git commit -m "Your message"

# Push
git push origin main

# Pull latest changes
git pull
```

---

## ✅ Quick Start Checklist

- [ ] PostgreSQL installed and running
- [ ] Database `delivery_app` created
- [ ] Python venv created and activated
- [ ] Backend dependencies installed (`pip install -r requirements.txt`)
- [ ] `.env` file created with correct credentials
- [ ] Migrations applied (`python manage.py migrate`)
- [ ] Superuser created
- [ ] Django server running (`python manage.py runserver`)
- [ ] Node.js installed
- [ ] Frontend dependencies installed (`npm install`)
- [ ] React app running (`npm start`)
- [ ] Can access login page at `http://localhost:3000`
- [ ] Can access admin at `http://localhost:8000/admin`

---

## 🎓 Learning Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [React Documentation](https://react.dev/)
- [PostgreSQL Tutorial](https://www.postgresqltutorial.com/)
- [JWT Authentication](https://jwt.io/introduction)

---

## 📞 Support

Αν αντιμετωπίζετε προβλήματα:

1. Ελέγξτε το Troubleshooting section
2. Δείτε τα logs (terminal output)
3. Ελέγξτε το Django admin για data inconsistencies
4. Επικοινωνήστε με τα μέλη της ομάδας

---

**Happy Coding! 🚀**
