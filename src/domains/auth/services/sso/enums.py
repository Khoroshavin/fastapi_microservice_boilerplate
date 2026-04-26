from enum import Enum


class SSOProviderEnum(str, Enum):
    GOOGLE = 'google'


class SSOPlatformEnum(str, Enum):
    WEB = 'web'
    MOBILE = 'mobile'
