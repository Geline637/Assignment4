# TechHire Premium Job Board API

A Django REST Framework API for a premium job board that implements field-level masking for freemium users.

## Features

- **JWT Authentication**: Secure token-based authentication
- **Field-Level Masking**: Sensitive job information is masked for free users
- **Search & Filtering**: Search jobs by title/description, filter by location
- **Pagination**: 10 jobs per page with customizable page size
- **Freemium Model**: Basic users see masked data, Premium users see full details

## Models

### JobPosting
- `title`: Job title
- `description`: Job description
- `location`: Job location
- `company_name`: Company name (masked for free users)
- `salary_range`: Salary information (masked for free users)
- `application_link`: Application URL (masked for free users)
- `created_at`: Creation timestamp

### UserProfile
- `user`: One-to-one relationship with Django User
- `has_active_subscription`: Boolean indicating premium status

## API Endpoints

### Authentication
- `POST /api/token/`: Obtain JWT token pair
- `POST /api/token/refresh/`: Refresh access token

### Jobs
- `GET /api/jobs/`: List all jobs (with pagination, search, filtering)
- `GET /api/jobs/{id}/`: Get single job details

### Query Parameters
- `search`: Search in title and description
- `location`: Filter by exact location match
- `page`: Pagination page number
- `page_size`: Items per page (max 100)

## Usage Examples

### 1. Get JWT Token
```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"premium_user","password":"password123"}'
```

### 2. List Jobs (Unauthenticated - Fields Masked)
```bash
curl http://127.0.0.1:8000/api/jobs/
```
Response includes `"company_name": "🔒 Premium Feature"` etc.

### 3. List Jobs (Premium User - Full Data)
```bash
curl -H "Authorization: Bearer <access_token>" \
  http://127.0.0.1:8000/api/jobs/
```

### 4. Search Jobs
```bash
curl "http://127.0.0.1:8000/api/jobs/?search=Python"
```

### 5. Filter by Location
```bash
curl "http://127.0.0.1:8000/api/jobs/?location=Remote"
```

## Setup

1. Install dependencies:
```bash
pip install djangorestframework djangorestframework-simplejwt django-filter
```

2. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

3. Load sample data:
```bash
python manage.py import_articles
```

4. Start server:
```bash
python manage.py runserver
```

## Sample Users

- **Free User**: `free_user` / `password123` (sees masked data)
- **Premium User**: `premium_user` / `password123` (sees full data)

## Security Features

- JWT authentication required for premium content
- Field-level masking in serializers
- No permission classes needed on views (logic handled in serializer)
- Secure handling of user subscription status