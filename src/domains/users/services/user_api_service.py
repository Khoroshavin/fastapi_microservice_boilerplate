from uuid import UUID
from typing import Optional, Dict, Any

from fastapi import UploadFile
from fastapi.responses import JSONResponse, Response

from loguru import logger

from modules.security.tokens.jwt import JWT
from modules.security.password.password import Password

from domains.auth import enums as auth_enums

from domains.users.dto import user_dto
from domains.users.models import user_models
from domains.users.messages.user_messages import UserMessage
from domains.users.exceptions.user_exceptions import UserException

from infra.storage.storage_service import StorageService

from app_msg_stream.routers.user.user_rabbit_router import UserRabbitProducer
from app_msg_stream.routers.user.user_kafka_router import UserKafkaProducer

from app_msg_stream.dto.user.user_messaging_dto import UserCreateDTO

from domains.users import tasks


class UserAPIService:
    def __init__(self):
        self.service: str = 'UserAPIService'

    async def user_registration(
        self,
        payload: user_dto.UserRegisterRequestDTO,
    ) -> JSONResponse:
        """
        User registration service
        """

        if payload.password:
            Password().is_strength(payload.password)
            payload.password = Password().hash(payload.password)

        is_user_exist: Optional[user_models.User] = await user_models.User.first(email=payload.email)

        if is_user_exist:
            raise UserException.already_registered()

        new_user: Optional[user_models.User] = await user_models.User.create(payload.model_dump(exclude_none=True))
        if not new_user:
            raise UserException.registration_failed()

        await tasks.send_verification_email({'user_uid': new_user.uid})

        await UserRabbitProducer.publish_user_create(UserCreateDTO(email=new_user.email))
        await UserKafkaProducer.publish_user_create(UserCreateDTO(email=new_user.email))

        return JSONResponse(
            status_code=201,
            content=user_dto.UserRegisterResponseDTO(
                access=JWT().create_access_token(str(new_user.uid), auth_enums.SignUpRoleEnum.user),
                refresh=JWT().create_refresh_token(str(new_user.uid), auth_enums.SignUpRoleEnum.user),
            ).model_dump(),
        )

    async def user_detail(self, user: user_models.User) -> JSONResponse:
        """
        Get user detail
        """
        return JSONResponse(
            status_code=200, content=user_dto.UserDetailResponseDTO.model_validate(user).model_dump(mode='json')
        )

    async def user_specific(
        self,
        user_model: user_models.User,
        user_specific_uid: UUID,
    ) -> JSONResponse:
        """
        Get specific user detail by uid.
        """

        user_specific_model: Optional[user_models.User] = await user_models.User.first(uid=str(user_specific_uid))

        if not user_specific_model:
            raise UserException.not_found()

        return JSONResponse(
            status_code=200, content=user_dto.UserDetailResponseDTO.model_validate(user_specific_model).model_dump()
        )

    async def user_update(self, user_model: user_models.User, payload: user_dto.UserUpdateRequestDTO) -> JSONResponse:
        """
        Update user profile
        """
        user_data_dump: dict = payload.model_dump(exclude_none=True, mode='json')

        if payload.email and payload.email != user_model.email:
            is_user_exist: Optional[user_models.User] = await user_models.User.first(email=payload.email)

            if is_user_exist:
                raise UserException.already_exists()
            else:
                user_data_dump['email'] = payload.email.lower()
                user_data_dump['is_email_verified'] = False

        if payload.phone and payload.phone != user_model.phone:
            is_user_exist: Optional[user_models.User] = await user_models.User.first(phone=payload.phone)

            if is_user_exist:
                raise UserException.already_exists()
            else:
                user_data_dump['phone'] = payload.phone
                user_data_dump['is_phone_verified'] = False

        is_updated: Optional[user_models.User] = await user_models.User.update(user_model.uid, user_data_dump)
        if not is_updated:
            logger.warning(f'USER UPDATE FAILED, entity: {user_model}, payload: {payload.model_dump(mode="json")}')
            raise UserException.update_failed()

        return JSONResponse(status_code=200, content={'detail': UserMessage.updated()})

    async def user_delete(
        self,
        user_model: user_models.User,
        payload: user_dto.UserDeleteRequestDTO,
    ) -> Response:
        """
        Delete user profile
        """
        if user_model.password:
            if not payload.password:
                raise UserException.password_required()

            if Password().hash_verify(payload.password, user_model.password):
                is_deleted: bool = await user_models.User.delete(user_model.uid)

                if not is_deleted:
                    raise UserException.deletion_failed()

                return Response(status_code=204)

            else:
                raise UserException.incorrect_credentials()

        else:
            is_deleted: bool = await user_models.User.delete(user_model.uid)
            if not is_deleted:
                raise UserException.deletion_failed()

            return Response(status_code=204)

    async def user_paginated(
        self,
        _user: user_models.User,
        page: Optional[int] = 1,
        page_size: Optional[int] = 50,
    ) -> JSONResponse:
        user_paginated: Dict[str, Any] = await user_models.User.paginated_offset(page, page_size)

        return JSONResponse(
            status_code=200,
            content=user_dto.UserListResponseDTO.model_validate(user_paginated).model_dump(),
        )

    async def avatar_upload(
        self,
        user: user_models.User,
        file: UploadFile,
    ) -> user_dto.AvatarUploadResponseDTO:
        if user.avatar_url:
            StorageService().delete(user.avatar_url)

        avatar_url = await StorageService().save(file, 'avatars')

        await user_models.User.update(user.uid, {'avatar_url': avatar_url})

        return user_dto.AvatarUploadResponseDTO(avatar_url=avatar_url)

    async def avatar_delete(
        self,
        user: user_models.User,
    ) -> user_dto.AvatarDeleteResponseDTO:
        if user.avatar_url:
            await user_models.User.update(user.uid, {'avatar_url': None})
            StorageService().delete(user.avatar_url)

        return user_dto.AvatarDeleteResponseDTO(detail=UserMessage.updated())
