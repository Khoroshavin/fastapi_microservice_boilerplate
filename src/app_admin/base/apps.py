from django.utils.translation import gettext_lazy as _
from django.apps import AppConfig


class BaseConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app_admin.base'
    verbose_name = _('Base')
    verbose_name_plural = _('Base')
