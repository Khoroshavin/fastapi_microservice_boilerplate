from django.utils.translation import gettext_lazy as _
from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app_admin.users'
    verbose_name = _('Users')
    verbose_name_plural = _('Users')
