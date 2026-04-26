from django.utils.translation import gettext_lazy as _
from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.contrib.auth.models import PermissionsMixin
from django.db import models

from app_admin.base.models import BaseModel


class UserManager(BaseUserManager):
    def create_user(self, email: str, password: str = None, **extra_fields) -> 'AdminUsers':
        user = self.model(email=self.normalize_email(email), **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email: str, password: str, **kwargs) -> 'AdminUsers':
        return self.create_user(email, password, is_superuser=True, is_staff=True, **kwargs)


class AdminUsers(BaseModel, AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(_('email'), max_length=64, unique=True, error_messages={'unique': 'email_already_used'})
    password = models.CharField(
        _('password'),
        max_length=128,
        help_text=_(
            'Hashed password | If password was filled in, will be hashed and stored | Updatable by SuperUser & Admin them self'
        ),
    )
    name = models.CharField(_('name'), max_length=64, blank=True)
    is_superuser = models.BooleanField(_('is superuser'), default=False, help_text=_('If superuser no group is needed'))
    is_active = models.BooleanField(_('is active'), default=True, help_text=_('Is able to login?'))
    is_staff = models.BooleanField(_('is staff'), default=False, help_text=_('Use this option for create Staff'))
    last_login = models.DateTimeField(_('last login'), auto_now_add=True, null=True, help_text=_('Last login time'))
    created_at = models.DateTimeField(_('created at'), auto_now_add=True, editable=False, help_text=_('Creation time'))
    objects = UserManager()
    USERNAME_FIELD = 'email'

    class Meta:
        verbose_name = _('Administrator')
        verbose_name_plural = _('Administrators')

    def __str__(self):
        return f'{self.email}'


class User(BaseModel):
    email = models.CharField(_('email'), max_length=32, unique=True)
    is_email_verified = models.BooleanField(_('is email verified'), default=False)
    password = models.CharField(_('password'), max_length=64, null=True)
    name = models.CharField(_('name'), max_length=16, null=True)
    surname = models.CharField(_('surname'), max_length=16, null=True)
    phone = models.CharField(_('phone'), max_length=16, null=True)
    is_phone_verified = models.BooleanField(_('is phone verified'), default=False)
    avatar_url = models.CharField(_('avatar url'), max_length=512, null=True, blank=True)

    class Meta:
        managed = False
        db_table = 'app_users'
        verbose_name = _('User')
        verbose_name_plural = _('Users')

    def __str__(self):
        return f'{self.email} | {self.uid}'
