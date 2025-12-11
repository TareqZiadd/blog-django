# Django Blog Project

A full-featured blog application built with Django.

## Features
- Blog posts with publish/draft status
- Tagging system (django-taggit)
- Comment system
- Email sharing functionality
- Sitemap support
- PostgreSQL database support

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/blog-django.git
cd blog-django
```

### 2. Create virtual environment
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure settings
Edit `mysite/settings.py` and add your credentials:

#### Secret Key
```python
SECRET_KEY = 'your-secret-key-here'
```
Generate a new secret key using:
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

#### Database (PostgreSQL)
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your-database-name',
        'USER': 'your-username',
        'PASSWORD': 'your-password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

#### Email Settings (Gmail SMTP)
```python
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```
> **Note:** Use [Gmail App Password](https://support.google.com/accounts/answer/185833) instead of your regular password.

### 5. Run migrations
```bash
python manage.py migrate
```

### 6. Create superuser
```bash
python manage.py createsuperuser
```

### 7. Run the development server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` to view the blog.

## Tech Stack
- Django 4.2
- PostgreSQL
- django-taggit
- Django Sites Framework
- Django Sitemaps

## License
MIT License
