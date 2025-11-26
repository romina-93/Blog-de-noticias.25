from .base import *

DEBUG = True

ALLOWED_HOSTS = ["*"]

SECRET_KEY = 'django-insecure-)cig#fj3wh9h(1ut6#ss%+nbrh1+x2_c#rp+o!^ezkv+ir^vut'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}