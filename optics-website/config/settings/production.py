import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent.parent

load_dotenv(BASE_DIR / ".env")

from .base import *

DEBUG = False

SECRET_KEY = os.getenv("DJANGO_SECRET_KEY")

if not SECRET_KEY:
    raise ValueError("DJANGO_SECRET_KEY is not configured.")

ALLOWED_HOSTS = [
    host.strip()
    for host in os.getenv("DJANGO_ALLOWED_HOSTS", "").split(",")
    if host.strip()
]

WAGTAILADMIN_BASE_URL = os.getenv("WAGTAILADMIN_BASE_URL")

if not WAGTAILADMIN_BASE_URL:
    raise ValueError("WAGTAILADMIN_BASE_URL is not configured.")

WAGTAILADMIN_BASE_URL = WAGTAILADMIN_BASE_URL.rstrip("/")

if not ALLOWED_HOSTS:
    raise ValueError("DJANGO_ALLOWED_HOSTS is not configured.")

STORAGES["staticfiles"]["BACKEND"] = (
    "django.contrib.staticfiles.storage.ManifestStaticFilesStorage"
)

SECURE_SSL_REDIRECT = True

SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = "DENY"