"""Settings for running the test suite without PostgreSQL.

    DJANGO_SETTINGS_MODULE=config.settings.test python manage.py test
"""

import os

os.environ.setdefault("DJANGO_SECRET_KEY", "test-only-secret-key")

from .development import *  # noqa: E402,F401,F403

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "test-db.sqlite3",  # noqa: F405
    }
}
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
