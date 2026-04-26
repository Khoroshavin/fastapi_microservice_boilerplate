import uuid6

from django.db import models
from django.utils.translation import gettext_lazy as _


class BaseModel(models.Model):
    uid = models.UUIDField(_('unique identifier'), default=uuid6.uuid7, unique=True, max_length=36)
    created_at = models.DateTimeField(
        _('created at'),
        auto_now_add=True,
        editable=False,
    )
    updated_at = models.DateTimeField(_('updated at'), auto_now=True, editable=False)

    class Meta:
        abstract = True
        managed = False

    def __str__(self):
        return f'{self.uid}'

    def __repr__(self) -> str:
        return f'<{self.__class__.__name__}: {self.uid}>'
