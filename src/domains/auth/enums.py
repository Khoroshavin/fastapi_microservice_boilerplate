from enum import Enum


class AuthMethodEnum(str, Enum):
    email = 'email'
    phone = 'phone'


class SignUpRoleEnum(str, Enum):
    user = 'user'


class AccessRoleEnum(str, Enum):
    USER = 'user'
    PROVIDER = 'provider'
