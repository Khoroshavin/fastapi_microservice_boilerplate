import requests
import pytest
from unittest.mock import patch, AsyncMock

from tests.api.user import entities as user_entities

from domains.auth.dto import auth_dto
from domains.auth import enums as auth_enums
from domains.users.dto import user_password_dto

from domains.users.dto import user_dto

from tests.mocks import Mocks
from tests.api.endpoints import Endpoints
from tests.api.api_client import ApiClient

from core.cache import Cache


class TestPassword:
    """Test password-related user operations"""

    @pytest.mark.anyio
    async def test_password_set(self, async_client, mock_rabbitmq, mock_kafka, mock_tasks_send_verification_email):
        """
        Test for change user password
        - Register a user without a password
        - Set a password
        - Set a password again - restricted
        - Auth with the new password
        - Delete user
        """

        user = user_entities.UserEntity()

        # - Register user without a password
        data = user_dto.UserRegisterRequestDTO(**user.data_without_password()).model_dump()

        expected_status = 201

        registration = await ApiClient(async_client).post(
            url=Endpoints().user(),
            expected_status=expected_status,
            data=data,
        )
        assert registration.status_code == expected_status

        registration_response = registration.json()
        registration_parsed: user_dto.UserRegisterResponseDTO = user_dto.UserRegisterResponseDTO.model_validate(
            registration_response
        )

        assert registration_parsed.access is not None
        assert registration_parsed.refresh is not None

        user.access_token = registration_parsed.access
        user.refresh_token = registration_parsed.refresh

        # - Set a password
        data = user_password_dto.UserPasswordSetRequestDTO(**user.data()).model_dump()

        expected_status = 200
        set_password = await ApiClient(async_client).post(
            url=Endpoints().user_password_set(),
            data=data,
            headers={'Authorization': f'Bearer {user.access_token}'},
        )
        assert set_password.status_code == expected_status
        set_password_response = set_password.json()
        user_dto.ResponseMessageDTO.model_validate(set_password_response)

        # - Set a password again - restricted
        data = user_password_dto.UserPasswordSetRequestDTO(**user.data()).model_dump()

        expected_status = 400
        set_password = await ApiClient(async_client).post(
            url=Endpoints().user_password_set(),
            data=data,
            expected_status=expected_status,
            headers={'Authorization': f'Bearer {user.access_token}'},
        )
        assert set_password.status_code == expected_status

        # - Auth with the new password
        data = auth_dto.AccessRequestDTO(**user.data()).model_dump()

        expected_status = 200
        auth = await ApiClient(async_client).post(
            url=Endpoints().auth_access(
                method=auth_enums.AuthMethodEnum.email.value, role=auth_enums.AccessRoleEnum.USER.value
            ),
            data=data,
        )
        assert auth.status_code == expected_status

        auth_response = auth.json()
        auth_parsed = auth_dto.AccessResponseDTO.model_validate(auth_response)

        user.access_token = auth_parsed.access
        user.refresh_token = auth_parsed.refresh

        # Delete user without password
        headers = {'Authorization': f'Bearer {user.access_token}'}

        data = user_dto.UserDeleteRequestDTO(
            **user.data(),
        ).model_dump()

        expected_status = 204
        res = await ApiClient(async_client).delete(
            url=Endpoints().user(),
            expected_status=expected_status,
            headers=headers,
            data=data,
        )
        assert res.status_code == expected_status

    @pytest.mark.anyio
    async def test_password_change(self, async_client, mock_rabbitmq, mock_kafka, mock_tasks_send_verification_email):
        """
        Test for change user password
        - Register a user with a password
        - Auth with the password
        - Change a password on the same old password
        - Change a password
        - Auth with the new password
        - Delete user
        """

        user = user_entities.UserEntity()

        new_user = user_entities.UserEntity()

        # - Register user with a password
        data = user_dto.UserRegisterRequestDTO(**user.data()).model_dump()

        expected_status = 201

        registration = await ApiClient(async_client).post(
            url=Endpoints().user(),
            expected_status=expected_status,
            data=data,
        )
        assert registration.status_code == expected_status

        registration_response = registration.json()
        registration_parsed: user_dto.UserRegisterResponseDTO = user_dto.UserRegisterResponseDTO.model_validate(
            registration_response
        )

        assert registration_parsed.access is not None
        assert registration_parsed.refresh is not None

        user.access_token = registration_parsed.access
        user.refresh_token = registration_parsed.refresh

        # - Auth with the password
        data = auth_dto.AccessRequestDTO(**user.data()).model_dump(mode='json')

        expected_status = 200
        auth = await ApiClient(async_client).post(
            url=Endpoints().auth_access(
                method=auth_enums.AuthMethodEnum.email.value, role=auth_enums.AccessRoleEnum.USER.value
            ),
            data=data,
        )
        assert auth.status_code == expected_status

        auth_response = auth.json()
        auth_parsed = auth_dto.AccessResponseDTO.model_validate(auth_response)

        user.access_token = auth_parsed.access
        user.refresh_token = auth_parsed.refresh

        # - Change a password on the same old password
        data = user_password_dto.UserPasswordChangeRequestDTO(
            old_password=user.password,
            new_password=user.password,
        ).model_dump(mode='json')

        expected_status = 400
        change_password = await ApiClient(async_client).post(
            url=Endpoints().user_password_change(),
            data=data,
            expected_status=expected_status,
            headers={'Authorization': f'Bearer {user.access_token}'},
        )
        assert change_password.status_code == expected_status
        change_password_response = change_password.json()
        user_dto.ResponseMessageDTO.model_validate(change_password_response)

        # - Change a password
        data = user_password_dto.UserPasswordChangeRequestDTO(
            old_password=user.password,
            new_password=new_user.password,
        ).model_dump(mode='json')

        expected_status = 200
        change_password = await ApiClient(async_client).post(
            url=Endpoints().user_password_change(),
            data=data,
            expected_status=expected_status,
            headers={'Authorization': f'Bearer {user.access_token}'},
        )
        assert change_password.status_code == expected_status
        change_password_response = change_password.json()
        user_dto.ResponseMessageDTO.model_validate(change_password_response)

        # - Auth with the new password
        data: dict = auth_dto.AccessRequestDTO(
            email=user.email,
            password=new_user.password,
        ).model_dump(mode='json')

        expected_status: int = 200
        auth: requests.Response = await ApiClient(async_client).post(
            url=Endpoints().auth_access(
                method=auth_enums.AuthMethodEnum.email.value,
                role=auth_enums.AccessRoleEnum.USER.value,
            ),
            data=data,
        )
        assert auth.status_code == expected_status

        auth_response = auth.json()
        auth_parsed = auth_dto.AccessResponseDTO.model_validate(auth_response)

        user.access_token = auth_parsed.access
        user.refresh_token = auth_parsed.refresh

        # - Delete user without password
        headers: dict = {'Authorization': f'Bearer {user.access_token}'}

        data: dict = user_dto.UserDeleteRequestDTO(
            password=new_user.password,
        ).model_dump(mode='json')

        expected_status: int = 204

        res: requests.Response = await ApiClient(async_client).delete(
            url=Endpoints().user(),
            expected_status=expected_status,
            headers=headers,
            data=data,
        )
        assert res.status_code == expected_status

    @pytest.mark.anyio
    async def test_password_forgot_email(
        self,
        async_client,
        mock_rabbitmq,
        mock_kafka,
        mock_tasks_send_verification_email,
        mock_tasks_send_forgot_password_email,
    ):
        """
        Test for forgot user password by email
        - Register a user
        - Request forgot password
        - Manually set code in cache (since a task is mocked)
        - Validate code
        - Submit a new password
        - Auth with the new password
        - Delete user
        """

        user = user_entities.UserEntity()
        new_password = user_entities.UserEntity().password

        # - Register user
        data = user_dto.UserRegisterRequestDTO(**user.data()).model_dump()
        res = await ApiClient(async_client).post(url=Endpoints().user(), expected_status=201, data=data)
        registration_parsed = user_dto.UserRegisterResponseDTO.model_validate(res.json())

        # - Get user uid from endpoint
        headers = {'Authorization': f'Bearer {registration_parsed.access}'}
        res = await ApiClient(async_client).get(url=Endpoints().user(), headers=headers, expected_status=200)
        user_detail = user_dto.UserDetailResponseDTO.model_validate(res.json())
        user_uid = str(user_detail.uid)

        # - Request forgot password
        data = user_password_dto.UserVerifyRequestRequestDTO(id=user.email).model_dump()
        await ApiClient(async_client).post(
            url=Endpoints().user_password_forgot_request(method=auth_enums.AuthMethodEnum.email.value),
            data=data,
            expected_status=200,
        )

        # - Manually set code in cache
        code: str = Mocks.EMAIL_CODE
        cache: Cache = Cache()
        cache_key: str = f'{cache.keys.forgot_password_email}:{code}'
        await cache.set(cache_key, user_uid)

        # - Validate code
        data = user_password_dto.UserForgotVerifCodeRequestDTO(code=code).model_dump()
        await ApiClient(async_client).post(
            url=Endpoints().user_password_forgot_validate(),
            params={'method': auth_enums.AuthMethodEnum.email.value},
            data=data,
            expected_status=200,
        )

        # - Submit new password
        data = user_password_dto.UserForgotSubmitRequestDTO(
            id=user.email,
            code=code,
            password=new_password,
        ).model_dump()
        await ApiClient(async_client).post(
            url=Endpoints().user_password_forgot_submit(method=auth_enums.AuthMethodEnum.email.value),
            data=data,
            expected_status=200,
        )

        # - Auth with the new password
        data = auth_dto.AccessRequestDTO(email=user.email, password=new_password).model_dump()
        auth = await ApiClient(async_client).post(
            url=Endpoints().auth_access(
                method=auth_enums.AuthMethodEnum.email.value, role=auth_enums.AccessRoleEnum.USER.value
            ),
            data=data,
            expected_status=200,
        )
        auth_response = auth.json()
        auth_parsed = auth_dto.AccessResponseDTO.model_validate(auth_response)

        # - Delete user
        headers = {'Authorization': f'Bearer {auth_parsed.access}'}
        await ApiClient(async_client).delete(
            url=Endpoints().user(),
            expected_status=204,
            headers=headers,
            data=user_dto.UserDeleteRequestDTO(password=new_password).model_dump(),
        )

    @pytest.mark.anyio
    async def test_password_forgot_phone(
        self, async_client, mock_rabbitmq, mock_kafka, mock_tasks_send_verification_email
    ):
        """
        Test for forgot user password by phone
        - Register a user
        - Request forgot password
        - Manually set code in cache (since SMS service is mocked)
        - Validate code
        - Submit a new password
        - Auth with the new password
        - Delete user
        """

        user = user_entities.UserEntity()
        new_password = user_entities.UserEntity().password

        # - Register user
        data = user_dto.UserRegisterRequestDTO(**user.data()).model_dump()
        res = await ApiClient(async_client).post(url=Endpoints().user(), expected_status=201, data=data)
        registration_parsed = user_dto.UserRegisterResponseDTO.model_validate(res.json())

        # - Get user uid from endpoint
        headers = {'Authorization': f'Bearer {registration_parsed.access}'}
        res = await ApiClient(async_client).get(url=Endpoints().user(), headers=headers, expected_status=200)
        user_detail = user_dto.UserDetailResponseDTO.model_validate(res.json())
        user_uid = str(user_detail.uid)

        # - Request forgot password
        data = user_password_dto.UserVerifyRequestRequestDTO(id=user.phone).model_dump()

        with patch(
            'domains.users.services.user_api_password_service.SmsService.send_message', new_callable=AsyncMock
        ) as m:
            m.return_value = True
            await ApiClient(async_client).post(
                url=Endpoints().user_password_forgot_request(method=auth_enums.AuthMethodEnum.phone.value),
                data=data,
                expected_status=200,
            )

        # - Manually set code in cache
        code: str = Mocks.PHONE_CODE
        cache: Cache = Cache()
        cache_key: str = f'{cache.keys.forgot_password_phone}:{code}'

        await cache.set(cache_key, user_uid)

        # - Validate code
        data = user_password_dto.UserForgotVerifCodeRequestDTO(code=code).model_dump()
        await ApiClient(async_client).post(
            url=Endpoints().user_password_forgot_validate(),
            params={'method': auth_enums.AuthMethodEnum.phone.value},
            data=data,
            expected_status=200,
        )

        # - Submit new password
        data = user_password_dto.UserForgotSubmitRequestDTO(
            id=user.phone,
            code=code,
            password=new_password,
        ).model_dump()
        await ApiClient(async_client).post(
            url=Endpoints().user_password_forgot_submit(method=auth_enums.AuthMethodEnum.phone.value),
            data=data,
            expected_status=200,
        )

        # - Auth with the new password
        data = auth_dto.AccessRequestDTO(email=user.email, password=new_password).model_dump()
        auth = await ApiClient(async_client).post(
            url=Endpoints().auth_access(
                method=auth_enums.AuthMethodEnum.email.value, role=auth_enums.AccessRoleEnum.USER.value
            ),
            data=data,
            expected_status=200,
        )
        auth_response = auth.json()
        auth_parsed = auth_dto.AccessResponseDTO.model_validate(auth_response)

        # - Delete user
        headers = {'Authorization': f'Bearer {auth_parsed.access}'}
        await ApiClient(async_client).delete(
            url=Endpoints().user(),
            expected_status=204,
            headers=headers,
            data=user_dto.UserDeleteRequestDTO(password=new_password).model_dump(),
        )
