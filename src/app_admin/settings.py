import os
from pathlib import Path

from django.templatetags.static import static

from core.settings import settings
from core.settings import postgres_settings
from core.settings import admin_settings

# ---------------- GENERAL --------------- #
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = settings.SECRET_KEY
DEBUG = bool(admin_settings.ADMIN_IS_DEBUG)

IS_DEVELOPMENT = bool(settings.IS_DEVELOPMENT)

# ----------------- I18N ----------------- #
TIME_ZONE = settings.TIME_ZONE
USE_I18N = True
USE_TZ = True
LANGUAGE_CODE = 'en'
LANGUAGES = [
    ('en', '🇬🇧 English'),
    ('ru', '🇷🇺 Русский'),
    ('cs', '🇨🇿 Česky'),
]
LOCALE_PATHS = [os.path.join(BASE_DIR, 'app_admin/i18n')]

AUTH_USER_MODEL = 'users.AdminUsers'
AUTHENTICATION_BACKENDS = ['django.contrib.auth.backends.ModelBackend']
TEST_EMAIL_BACKEND = 'django.modules.base.mail.backends.locmem.EmailBackend'
MAX_UPLOAD_SIZE = 5242880

# ----------------- URLs ----------------- #
ALLOWED_HOSTS = admin_settings.ADMIN_ALLOWED_HOSTS.split(',')
# CORS_ORIGIN_WHITELIST = admin_settings.ADMIN_CORS_ORIGIN_WHITELIST.split(',')
# CSRF_TRUSTED_ORIGINS = admin_settings.ADMIN_CSRF_TRUSTED_ORIGINS.split(',')
# CORS_ALLOWED_ORIGINS = admin_settings.ADMIN_CORS_ORIGIN_WHITELIST.split(',')

ROOT_URLCONF = 'app_admin.urls'

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'static')

STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'app_admin', 'assets'),
]

WSGI_APPLICATION = 'app_admin.wsgi.application'
ASGI_APPLICATION = 'app_admin.asgi.application'

INSTALLED_APPS = [
    'unfold',  # before django.contrib.admin
    'unfold.contrib.filters',  # optional, if special filters are needed
    'unfold.contrib.forms',  # optional, if special form elements are needed
    'unfold.contrib.inlines',  # optional, if special inlines are needed
    # 'unfold.contrib.import_export', # optional, if django-import-export package is used
    # 'unfold.contrib.guardian', # optional, if django-guardian package is used
    # 'unfold.contrib.simple_history', # optional, if django-simple-history package is used
    'django.contrib.auth',
    'django.contrib.admin',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'whitenoise.runserver_nostatic',
    'django.contrib.staticfiles',
    'django.contrib.humanize',
    'app_admin.base',
    'app_admin.users',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.locale.LocaleMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ]
        },
    }
]

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'HOST': postgres_settings.PGBOUNCER_HOST,
        'NAME': postgres_settings.POSTGRES_DB,
        'USER': postgres_settings.POSTGRES_USER,
        'PASSWORD': postgres_settings.POSTGRES_PASSWORD,
        'PORT': postgres_settings.PGBOUNCER_PORT,
    }
}

UNFOLD = {
    'SITE_TITLE': f'{settings.PROJECT_NAME} Admin panel',
    'SITE_HEADER': settings.PROJECT_NAME,
    'SITE_URL': f'{settings.BACKEND_DOMAIN_ADMIN}',
    'ENVIRONMENT': 'settings.environment',
    'SITE_DROPDOWN': [
        {
            'icon': 'home',
            'title': 'Home page',
            'link': f'{settings.BACKEND_DOMAIN_ADMIN}',
        },
        {
            'icon': 'list',
            'title': 'Swagger',
            'link': f'{settings.BACKEND_DOMAIN}/api/swagger/',
            'attrs': {
                'target': '_blank',
            },
        },
        {
            'icon': 'list',
            'title': 'Redoc',
            'link': f'{settings.BACKEND_DOMAIN}/api/redoc/',
            'attrs': {
                'target': '_blank',
            },
        },
    ],
    'SITE_ICON': {
        'light': lambda request: static('/app_light.png'),
        'dark': lambda request: static('/app_dark.png'),
    },
    'SITE_FAVICONS': [
        {
            'rel': 'icon',
            'sizes': '32x32',
            'type': 'image/png',
            'href': lambda request: static('/favicon.png'),
        },
    ],
    'SHOW_VIEW_ON_SITE': False,  # show/hide 'View on site' button, default: True
    'SHOW_BACK_BUTTON': True,  # show/hide 'Back' button on changeform in header, default: False
    'SHOW_LANGUAGES': True,  # show/hide language switcher in header, default: False
    'LANGUAGE_FLAGS': {
        'en': '🇬🇧',
        'ru': '🇷🇺',
        'cs': '🇨🇿',
    },
    'LOGIN': {
        'image': lambda request: static('/login.jpg'),
    },
    'SIDEBAR': {
        'show_search': True,  # Search in applications and models names
        'show_all_applications': True,  # Dropdown with all applications and models
    },
}


def environment(request) -> list:
    label_color_map: dict = {'DEV': 'success', 'TEST': 'info', 'STAGING': 'warning', 'PRODUCTION': 'danger'}
    color: str = label_color_map.get(settings.ENVIRONMENT, 'success')

    return [f'{settings.ENVIRONMENT} - v{settings.APP_VERSION}', color]
