import jwt
import pytz

from typing import Optional
from datetime import datetime, timedelta

from pydantic import BaseModel

from loguru import logger
from core.settings import settings
from core.settings import jwt_settings
from core.exceptions.common_exception import CommonException


class Payload(BaseModel):
    sub: Optional[str] = None
    role: Optional[str] = None
    iss: Optional[str] = None
    aud: Optional[str] = None
    iat: Optional[datetime] = None
    exp: Optional[datetime] = None
    # azp: Optional[str] = None


class JWT:
    def __init__(self):
        self.service: str = 'JWT'
        self.tz: pytz.BaseTzInfo = pytz.timezone(settings.TIME_ZONE)
        self.__algorithm: str = jwt_settings.JWT_ALGORITHM
        self.__secret: str = jwt_settings.JWT_SECRET_KEY
        self.__issuer: str = f'{settings.PROJECT_NAME}'
        self.__audience: str = f'{settings.PROJECT_NAME}:{settings.BACKEND_DOMAIN}'
        self.__issued_at: datetime = datetime.now(tz=self.tz)
        self.__exp_access: datetime = datetime.now(tz=self.tz) + timedelta(hours=jwt_settings.JWT_ACCESS_EXPIRATION)
        self.__exp_refresh: datetime = datetime.now(tz=self.tz) + timedelta(hours=jwt_settings.JWT_REFRESH_EXPIRATION)

        self.__payload = Payload(iss=self.__issuer, aud=self.__audience, iat=self.__issued_at)

    def __create_token(self) -> str:
        return jwt.encode(self.__payload.model_dump(), self.__secret, algorithm=self.__algorithm)

    def create_access_token(self, uid: str, role: str) -> str:
        self.__payload.sub = uid
        self.__payload.role = role
        self.__payload.exp = self.__exp_access

        return self.__create_token()

    def create_refresh_token(self, uid: str, role: str) -> str:
        self.__payload.sub = uid
        self.__payload.role = role
        self.__payload.exp = self.__exp_refresh

        return self.__create_token()

    def decode_token(self, credentials: str, expected_role: str) -> str:
        try:
            payload = jwt.decode(
                credentials,
                self.__secret,
                algorithms=[self.__algorithm],
                options={
                    'require': [
                        'sub',
                        'role',
                        'iss',
                        'aud',
                        'iat',
                        'exp',
                    ]
                },
                issuer=self.__issuer,
                audience=self.__audience,
            )

            token_role: Optional[str] = payload.get('role', None)
            if not token_role or token_role != expected_role:
                raise CommonException.unauthorized()

            uid: Optional[str] = payload.get('sub', None)

            if not uid:
                raise CommonException.unauthorized()

            return uid

        except Exception as e:
            logger.error(
                f'Failed to decode token, credentials: {credentials}, expected_role: {expected_role}, Error: {e}'
            )
            raise CommonException.unauthorized()
