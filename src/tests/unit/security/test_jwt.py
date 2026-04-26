from uuid6 import uuid7

from modules.security.tokens.jwt import JWT
from domains.auth import enums as auth_enums


def test_create_access_token():
    uid: str = str(uuid7())
    JWT().create_access_token(uid, auth_enums.AccessRoleEnum.USER.value)


def test_create_refresh_token():
    uid: str = str(uuid7())
    JWT().create_refresh_token(uid, auth_enums.AccessRoleEnum.USER.value)


def test_decode_access():
    access_uid: str = str(uuid7())
    access_token: str = JWT().create_access_token(access_uid, auth_enums.AccessRoleEnum.USER.value)
    access_decoded: str = JWT().decode_token(access_token, auth_enums.AccessRoleEnum.USER.value)
    assert access_decoded == access_uid


def test_decode_refresh():
    refresh_uid: str = str(uuid7())
    refresh_token: str = JWT().create_refresh_token(refresh_uid, auth_enums.AccessRoleEnum.USER.value)
    refresh_decoded: str = JWT().decode_token(refresh_token, auth_enums.AccessRoleEnum.USER.value)
    assert refresh_decoded == refresh_uid
