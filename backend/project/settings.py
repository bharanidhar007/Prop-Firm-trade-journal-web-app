from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'replace-this-with-env-secret'
DEBUG = True

ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'corsheaders',
    'core',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'project.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = []

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True
STATIC_URL = '/static/'

CORS_ALLOW_ALL_ORIGINS = True

# --- ENV-friendly production settings ---
from pathlib import Path as _P
import os as _os

# Load .env if present (for local development)
try:
    from dotenv import load_dotenv as _load_dotenv
    _load_dotenv(_P(__file__).resolve().parent.parent / '.env')
except Exception:
    pass

DATABASE_URL = _os.environ.get('DATABASE_URL')  # optional, e.g. postgres://user:pass@host:5432/db
if DATABASE_URL:
    import dj_database_url as _dj_db
    DATABASES['default'] = _dj_db.parse(DATABASE_URL, conn_max_age=600)
else:
    # read PG envs if provided, otherwise keep sqlite default
    PG_NAME = _os.environ.get('POSTGRES_DB')
    PG_USER = _os.environ.get('POSTGRES_USER')
    PG_PASS = _os.environ.get('POSTGRES_PASSWORD')
    PG_HOST = _os.environ.get('POSTGRES_HOST')
    PG_PORT = _os.environ.get('POSTGRES_PORT', '5432')
    if PG_NAME and PG_USER and PG_HOST:
        DATABASES['default'] = {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': PG_NAME,
            'USER': PG_USER,
            'PASSWORD': PG_PASS,
            'HOST': PG_HOST,
            'PORT': PG_PORT,
        }

# REST framework & JWT
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    )
}

from datetime import timedelta as _td
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': _td(days=7),
    'AUTH_HEADER_TYPES': ('Bearer',),
}

# Allow frontend origin via env
CORS_ALLOWED_ORIGINS = _os.environ.get('CORS_ALLOWED_ORIGINS', '').split(',') if _os.environ.get('CORS_ALLOWED_ORIGINS') else []
if not CORS_ALLOWED_ORIGINS:
    CORS_ALLOW_ALL_ORIGINS = True
