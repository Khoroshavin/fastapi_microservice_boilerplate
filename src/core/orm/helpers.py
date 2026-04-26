import re
import uuid

from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy import types


def to_snake_case(text: str) -> str:
    text = re.sub(r'([A-Z]+)([A-Z][a-z])', r'\1_\2', text)  # Split HTTPResponse -> HTTP_Response

    text = re.sub(r'([a-z\d])([A-Z])', r'\1_\2', text)  # Split camelCase -> camel_Case

    text = re.sub(r'[-\s]+', '_', text)  # Replace dashes and spaces with underscore

    text = re.sub(r'_+', '_', text)  # Remove duplicate underscores

    return text.strip('_')  # Strip leading/trailing underscores


class GUID(types.TypeDecorator):
    """UUID for Postgres + SQLite"""

    impl = types.CHAR(36)
    cache_ok = True

    def load_dialect_impl(self, dialect):
        if dialect.name == 'postgresql':
            return dialect.type_descriptor(PG_UUID())
        else:
            return dialect.type_descriptor(types.CHAR(36))

    def process_bind_param(self, value, dialect):
        if value is None:
            return value
        return str(value)

    def process_result_value(self, value, dialect):
        if value is None:
            return value
        if isinstance(value, uuid.UUID):
            return value
        return uuid.UUID(value)
