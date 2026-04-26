from django.utils.translation import gettext_lazy as _
from django.utils.html import format_html
from django.contrib import admin, messages

from unfold.admin import ModelAdmin
from unfold.contrib.filters.admin import (
    RangeDateFilter,
    BooleanRadioFilter,
)

from core.settings import settings
from app_admin.users import models as user_models


@admin.register(user_models.AdminUsers)
class AdminUsers(ModelAdmin):
    search_fields = ['name', 'email', 'uid']
    readonly_fields = [
        'uid',
        'created_at',
        'updated_at',
        'last_login',
    ]
    list_display = ['email', 'name', 'is_active', 'is_staff', 'is_superuser']
    list_filter = [
        ('is_active', BooleanRadioFilter),
        ('is_staff', BooleanRadioFilter),
        ('is_superuser', BooleanRadioFilter),
        ('last_login', RangeDateFilter),
        ('created_at', RangeDateFilter),
    ]
    filter_horizontal = [
        'groups',
        'user_permissions',
    ]

    fieldsets = [
        (_('Personal info'), {'fields': ['email', 'name']}),
        (
            _('Permissions'),
            {
                'classes': ['collapse'],
                'fields': [
                    'is_staff',
                    'is_superuser',
                    'is_active',
                    'groups',
                    'user_permissions',
                ],
            },
        ),
        (_('Credentials'), {'classes': ['collapse'], 'fields': ['password']}),
        (_('Meta'), {'classes': ['collapse'], 'fields': ['uid', 'last_login', 'created_at', 'updated_at']}),
    ]

    def has_add_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser

    def save_model(self, request, obj, form, change):
        original_obj = None
        if change:
            original_obj = user_models.AdminUsers.objects.get(pk=obj.pk)

        if not obj.password:
            super().save_model(request, obj, form, change)
            return

        errors = False

        if (obj.is_superuser or obj.is_staff) and not request.user.is_superuser:
            messages.error(request, _('ERROR: not allowed to set superuser/staff'))
            errors = True

        is_editing_other_user = request.user != obj and request.user.is_superuser

        if obj.password and not obj.password.startswith('pbkdf2_sha256'):
            if is_editing_other_user:
                if original_obj and original_obj.password or obj.is_superuser:
                    messages.error(request, _('ERROR: cannot change password of other superuser'))
                    errors = True
                else:
                    obj.set_password(obj.password)
            elif request.user == obj or request.user.is_superuser:
                obj.set_password(obj.password)
            else:
                messages.error(request, _('ERROR: not allowed to change password'))
                errors = True

        if (
            is_editing_other_user
            and original_obj
            and original_obj.email
            and obj.email != original_obj.email
            and obj.is_superuser
        ):
            messages.error(request, _('ERROR: cannot change email of other user'))
            obj.email = original_obj.email
            errors = True

        if not errors:
            super().save_model(request, obj, form, change)


@admin.register(user_models.User)
class User(ModelAdmin):
    search_fields = ['uid', 'email', 'name', 'surname']
    readonly_fields = [
        'uid',
        'created_at',
        'updated_at',
        'password',
        'avatar_preview',
    ]
    list_display = ['email', 'created_at']
    list_filter = [
        ('created_at', RangeDateFilter),
        ('is_email_verified', BooleanRadioFilter),
        ('is_phone_verified', BooleanRadioFilter),
    ]

    fieldsets = [
        (_('Personal info'), {'fields': ['name', 'surname', 'avatar_url', 'avatar_preview']}),
        (_('Contacts'), {'fields': ['email', 'is_email_verified', 'phone', 'is_phone_verified']}),
        (_('Credentials'), {'classes': ['collapse'], 'fields': ['password']}),
        (_('Meta'), {'classes': ['collapse'], 'fields': ['uid', 'created_at', 'updated_at']}),
    ]

    def avatar_preview(self, obj):
        if obj.avatar_url:
            print('obj.avatar_url: ', obj.avatar_url)
            return format_html(
                '<img src="{}" style="max-width: 200px;" />', f'{settings.BACKEND_DOMAIN_ADMIN}/{obj.avatar_url}'
            )
        return 'No Image'

    avatar_preview.short_description = 'Avatar preview'

    def has_add_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser
