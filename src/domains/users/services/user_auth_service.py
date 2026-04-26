from typing import Optional

from core.exceptions.common_exception import CommonException

from domains.auth import enums as auth_enums
from domains.auth.dto import auth_dto

from domains.users.models import user_models
from domains.users.exceptions.user_auth_exceptions import UserAuthException
from domains.users.exceptions.user_exceptions import UserException

from modules.security.password.password import Password
from modules.security.tokens.jwt import JWT


class UserAuthService:
    def __init__(self):
        self.allowed_access_methods: list = [
            auth_enums.AuthMethodEnum.email,
        ]

    async def access(
        self,
        method: auth_enums.AuthMethodEnum,
        role: auth_enums.AccessRoleEnum,
        payload: auth_dto.AccessRequestDTO,
    ) -> Optional[auth_dto.AccessResponseDTO]:
        """
        User Auth access
        """

        if method not in self.allowed_access_methods:
            raise CommonException.method_not_allowed()

        if method == auth_enums.AuthMethodEnum.email and not payload.email:
            raise UserAuthException.field_email_is_required()

        if method == auth_enums.AuthMethodEnum.phone and not payload.phone:
            raise UserAuthException.field_phone_is_required()

        user_model: Optional[user_models.User] = None

        if method.email:
            user_model = await user_models.User.first(email=payload.email)
            # if user_model and not user_model.is_email_verified:
            #     raise UserException.email_not_verified()
        elif method.phone:
            user_model = await user_models.User.first(phone=payload.phone)
            # if user_model and not user_model.is_phone_verified:
            #     raise UserException.email_not_verified()

        if not user_model:
            raise UserException.not_found()

        if not user_model.password:
            raise UserException.no_password()

        is_valid_password: bool = Password().hash_verify(payload.password, user_model.password)

        if not is_valid_password:
            raise CommonException.unauthorized()

        return auth_dto.AccessResponseDTO(
            access=JWT().create_access_token(str(user_model.uid), role),
            refresh=JWT().create_refresh_token(str(user_model.uid), role),
        )

    async def refresh(
        self,
        role: auth_enums.AccessRoleEnum,
        payload: auth_dto.RefreshRequestDTO,
    ) -> auth_dto.AccessResponseDTO:
        """
        User Auth refresh
        """

        uid: str = JWT().decode_token(payload.refresh, role)
        if not uid:
            raise CommonException.unauthorized()

        user_model: Optional[user_models.User] = await user_models.User.first(uid=uid)
        if not user_model:
            raise CommonException.unauthorized()

        # Uncomment if email verification is required
        # if not user_model.is_email_verified:
        #     raise UserException.email_not_verified()

        return auth_dto.AccessResponseDTO(
            access=JWT().create_access_token(str(user_model.uid), role),
            refresh=JWT().create_refresh_token(str(user_model.uid), role),
        )
