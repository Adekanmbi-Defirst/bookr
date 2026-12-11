from django.apps import AppConfig
from django.contrib.admin import apps


class ReviewsAdminConfig(apps.AdminConfig):
    default_site = 'admin.BookrAdminSite'
    default = False


class ReviewsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'reviews'
