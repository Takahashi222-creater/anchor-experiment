from os import environ
import os
import dj_database_url

SECRET_KEY = environ.get('SECRET_KEY', '8157436333512')

SESSION_CONFIGS = [
    dict(
        name='anchor_test',
        app_sequence=['app_anchor'],
        num_demo_participants=10,
    ),
]

ROOMS = [
    dict(
        name='anchor_test_room',
        display_name='オンラインアンカー実験',
        participant_label_file='_rooms/anchor_test_room.txt',
    ),
]

SESSION_CONFIG_DEFAULTS = dict(
    real_world_currency_per_point=1.00,
    participation_fee=0.00,
    doc="",
)

PARTICIPANT_FIELDS = []
SESSION_FIELDS = []

LANGUAGE_CODE = 'en'
REAL_WORLD_CURRENCY_CODE = 'USD'
USE_POINTS = True

ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = environ.get('OTREE_ADMIN_PASSWORD')

ALLOWED_HOSTS = [host for host in environ.get('ALLOWED_HOSTS', '*').split(',') if host]

DATABASES = {
    'default': dj_database_url.config(default='sqlite:///db.sqlite3')
}

DEMO_PAGE_INTRO_HTML = """"""