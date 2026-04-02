# Finance Data Processing and Access Control Backend

A Django REST Framework backend for a finance dashboard system with role-based access control.

---

## Tech Stack

- Python / Django
- Django REST Framework
- SQLite (database)
- PyJWT (token authentication)

---

## Setup Instructions

```bash
# 1. Clone the project
cd finance_project

# 2. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run migrations
python manage.py makemigrations
python manage.py migrate

# 5. Create admin user
python tests/test_users.py

# 6. Start the server
python manage.py runserver
```

> This will create an admin user with email `admin@gmail.com` and password `admin123`. If the admin already exists, it will print a message and skip creation.

---

## Authentication

This project uses JWT token authentication.

**Login to get token:**
```
POST /api/users/login/
{
    "email": "admin@gmail.com",
    "password": "admin123"
}
```

**Use token in all requests:**
```
Authorization: Bearer <token>
```

Token expires after 24 hours.

---

## Roles & Permissions

| Endpoint | Admin | Analyst | Viewer |
|---|---|---|---|
| POST /api/users/login/ | ✅ | ✅ | ✅ |
| POST /api/users/create/ | ✅ | ❌ | ❌ |
| GET /api/users/all/ | ✅ | ❌ | ❌ |
| PUT /api/users/{id}/update/ | ✅ | ❌ | ❌ |
| POST /api/finance/records/create/ | ✅ | ❌ | ❌ |
| GET /api/finance/records/ | ✅ | ✅ | ✅ |
| GET /api/finance/records/filter/ | ✅ | ✅ | ✅ |
| PUT /api/finance/records/{id}/update/ | ✅ | ❌ | ❌ |
| PUT /api/finance/records/{id}/delete/ | ✅ | ❌ | ❌ |
| GET /api/finance/records/dashboard/ | ✅ | ✅ | ❌ |

---

## API Endpoints

### Users

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/users/login/ | Login and get JWT token |
| POST | /api/users/create/ | Create a new user (admin only) |
| GET | /api/users/all/ | Get all users (admin only) |
| PUT | /api/users/{id}/update/ | Update user details (admin only) |

### Finance Records

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/finance/records/create/ | Create a financial record |
| GET | /api/finance/records/ | Get all records (paginated) |
| GET | /api/finance/records/filter/ | Filter records by type, category, date |
| PUT | /api/finance/records/{id}/update/ | Update a record |
| PUT | /api/finance/records/{id}/delete/ | Soft delete a record |
| GET | /api/finance/records/dashboard/ | Get dashboard summary |

### Filtering

```
GET /api/finance/records/filter/?type=expense
GET /api/finance/records/filter/?category=rent
GET /api/finance/records/filter/?date=2024-01-01
GET /api/finance/records/filter/?type=expense&category=rent
```

### Pagination

```
GET /api/finance/records/?page=1&page_size=10
```

### Dashboard Summary Response

```json
{
    "total_income": 5000,
    "total_expense": 2000,
    "net_balance": 3000,
    "category_totals": {
        "salary (income)": 5000,
        "rent (expense)": 2000
    },
    "recent_activity": [...],
    "monthly_trends": {
        "1": {"income": 5000, "expense": 2000},
        "2": {"income": 6000, "expense": 3000}
    }
}
```

---

## Assumptions

- No public registration — users are created by admin only
- First admin user must be created directly via the create user API (no superuser needed)
- Passwords are stored as plain text (not hashed) — suitable for assessment only
- SQLite is used as the database for simplicity
- JWT secret key is hardcoded — should be moved to `.env` in production
- Soft delete is used for financial records — records are marked as deleted but not removed from DB

---

## Tradeoffs

- Used custom User model instead of Django's built-in to keep it simple and avoid unnecessary complexity
- Used middleware for access control instead of DRF permissions for centralized role checking
- Rate limiting is configured via DRF throttling (100 requests/day for anonymous, 1000/day for authenticated users)
