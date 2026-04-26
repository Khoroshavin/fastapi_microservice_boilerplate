from enum import Enum


class CodeType(str, Enum):
    VERIFY_EMAIL = 'VERIFY_EMAIL'
    VERIFY_PHONE = 'VERIFY_PHONE'
    FORGOT_PASSWORD = 'FORGOT_PASSWORD'
