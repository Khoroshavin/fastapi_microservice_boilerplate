from typing import List, Optional, Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, UploadFile, File

from modules.security.guards.user_guards import UserGuards

from domains.users.dto import user_dto
from domains.users.models import user_models
from domains.users.services.user_api_service import UserAPIService


class UserRouter:
    r: APIRouter = APIRouter(
        prefix='/user',
        tags=['user v1'],
    )

    @staticmethod
    @r.post(
        '/',
        response_model=user_dto.UserRegisterResponseDTO,
        summary='User registration',
        status_code=201,
    )
    async def registration(
        payload: user_dto.UserRegisterRequestDTO,
    ):
        """
        # User registration
        ```
        * payload: UserRegisterRequestDTO
        * return: UserRegisterResponseDTO
        ```
        """
        return await UserAPIService().user_registration(payload)

    @staticmethod
    @r.get(
        '/',
        response_model=user_dto.UserDetailResponseDTO,
        summary='User detail profile',
        status_code=200,
    )
    async def detail(
        user: Annotated[user_models.User, Depends(UserGuards.auth)],
        user_uid: Optional[UUID] = None,
    ):
        """
        # User detail or specific user detail by User UID
        ```
        * return: UserDetailResponseDTO
        ```
        """
        if user_uid:
            return await UserAPIService().user_specific(user, user_uid)

        return await UserAPIService().user_detail(user)

    @staticmethod
    @r.patch(
        '/',
        response_model=user_dto.ResponseMessageDTO,
        summary='User update profile',
    )
    async def update(
        payload: user_dto.UserUpdateRequestDTO,
        user: Annotated[user_models.User, Depends(UserGuards.auth)],
    ):
        """
        # User update profile
        This endpoint allows a user to update their profile information.
        If User change email, it will be set to unverified.
        If user change phone, it will be set to unverified.
        ```
        * payload: UserUpdateRequestDTO
        * return: ResponseMessageDTO
        ```
        """
        return await UserAPIService().user_update(user, payload)

    @staticmethod
    @r.delete(
        '/',
        summary='User delete account',
        status_code=204,
    )
    async def account_delete(
        payload: user_dto.UserDeleteRequestDTO,
        user: Annotated[user_models.User, Depends(UserGuards.auth)],
    ):
        """
        # User delete account
        This endpoint allows a user to delete their account.
        It requires the user to be authenticated and provide password confirmation.
        If user have not set password, account will delete without confirmation.
        ```
        * payload: UserDeleteRequestDTO
        ```
        """
        return await UserAPIService().user_delete(user, payload)

    @staticmethod
    @r.get(
        '/paginated/',
        response_model=List[Optional[user_dto.UserDetailResponseDTO]],
        summary='User detail profile',
        status_code=200,
    )
    async def paginated(
        user: Annotated[user_models.User, Depends(UserGuards.auth)],
        page: Optional[int] = 1,
        page_size: Optional[int] = 50,
    ):
        """
        # User paginated
        ```
        * return: List[Optional[UserDetailResponseDTO]]
        ```
        """
        return await UserAPIService().user_paginated(user, page, page_size)


class UserAvatarRouter:
    r: APIRouter = APIRouter(
        prefix='/user/avatar',
        tags=['user avatar v1'],
    )

    @staticmethod
    @r.post(
        '/',
        summary='Avatar upload',
        status_code=200,
    )
    async def avatar_upload(
        user: Annotated[user_models.User, Depends(UserGuards.auth)],
        file: Annotated[UploadFile, File(...)],
        # file: UploadFile = File(...),
    ) -> user_dto.AvatarUploadResponseDTO:
        """
        # Avatar upload
        ```
        * file: image file (jpeg, png, webp)
        * return: AvatarUploadResponseDTO
        ```
        """
        return await UserAPIService().avatar_upload(user, file)

    @staticmethod
    @r.delete(
        '/',
        summary='Avatar delete',
        status_code=200,
    )
    async def avatar_delete(
        user: Annotated[user_models.User, Depends(UserGuards.auth)],
    ) -> user_dto.AvatarDeleteResponseDTO:
        """
        # Avatar delete
        ```
        * return: AvatarDeleteResponseDTO
        ```
        """
        return await UserAPIService().avatar_delete(user)
