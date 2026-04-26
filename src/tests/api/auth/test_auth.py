import pytest
from unittest.mock import patch, AsyncMock

from domains.auth.dto import auth_dto
from domains.users.dto import user_dto
from domains.auth import enums as auth_enums

from app_msg_stream.topics.user import user_topics
from app_msg_stream.queues.user import user_queues

from tests.api.endpoints import Endpoints
from tests.api.api_client import ApiClient

from tests.api.user import entities as user_entities


class TestAuthValidation:
    """Test cases for Auth validation"""

    @pytest.mark.anyio
    async def test_auth_wrong_method(self, async_client):
        """Test for the wrong method in Auth access"""

        data = auth_dto.AccessRequestDTO(**user_entities.UserEntity().data()).model_dump()

        expected_status = 422

        res = await ApiClient(async_client).post(
            url=Endpoints().auth_access(method='incorrect_method', role=auth_enums.AccessRoleEnum.USER.value),
            expected_status=expected_status,
            data=data,
        )
        assert res.status_code == expected_status

    @pytest.mark.anyio
    async def test_auth_email_wrong_role(self, async_client):
        """Test for a wrong role by email method in Auth access"""
        data = auth_dto.AccessRequestDTO(**user_entities.UserEntity().data()).model_dump()

        expected_status = 422

        res = await ApiClient(async_client).post(
            url=Endpoints().auth_access(method=auth_enums.AuthMethodEnum.email.value, role='incorrect_role'),
            expected_status=expected_status,
            data=data,
        )
        assert res.status_code == 422

    @pytest.mark.anyio
    async def test_auth_phone_wrong_role(self, async_client):
        """Test for a wrong role by email method in Auth access"""

        data = auth_dto.AccessRequestDTO(**user_entities.UserEntity().data()).model_dump()

        expected_status = 422

        res = await ApiClient(async_client).post(
            url=Endpoints().auth_access(method=auth_enums.AuthMethodEnum.phone.value, role='incorrect_role'),
            expected_status=expected_status,
            data=data,
        )
        assert res.status_code == expected_status

    @pytest.mark.anyio
    async def test_no_existing_user(self, async_client):
        """Test for non-existing user in Auth access"""

        expected_status = 404

        data: dict = auth_dto.AccessRequestDTO(**user_entities.UserEntity().data()).model_dump()

        res = await ApiClient(async_client).post(
            url=Endpoints().auth_access(
                method=auth_enums.AuthMethodEnum.email.value,
                role=auth_enums.AccessRoleEnum.USER.value,
            ),
            expected_status=expected_status,
            data=data,
        )
        assert res.status_code == expected_status

    @pytest.mark.anyio
    async def test_missing_email(self, async_client):
        """Test for missing email in Auth access"""

        expected_status = 422

        user = user_entities.UserEntity()
        data = {'phone': user.phone}

        res = await ApiClient(async_client).post(
            url=Endpoints().auth_access(
                method=auth_enums.AuthMethodEnum.phone.value, role=auth_enums.AccessRoleEnum.USER.value
            ),
            expected_status=expected_status,
            data=data,
        )
        assert res.status_code == expected_status

    @pytest.mark.anyio
    async def test_missing_password(self, async_client):
        """Test for missing password in Auth access"""

        expected_status = 422

        user = user_entities.UserEntity()
        data = {'email': user.email}

        res = await ApiClient(async_client).post(
            url=Endpoints().auth_access(
                method=auth_enums.AuthMethodEnum.phone.value, role=auth_enums.AccessRoleEnum.USER.value
            ),
            expected_status=expected_status,
            data=data,
        )
        assert res.status_code == expected_status


shared_valid_user = user_entities.UserEntity()


class TestAuthValid:
    @pytest.mark.anyio
    async def test_preparation_registration(self, async_client, mock_rabbitmq, mock_kafka):
        """Test preparation
        -registration
        """

        # User registration
        with patch(
            'domains.users.services.user_api_service.tasks.send_verification_email', new_callable=AsyncMock
        ) as mock_send:
            mock_send.return_value = None

            expected_status = 201
            registration = await ApiClient(async_client).post(
                url=Endpoints().user(),
                expected_status=expected_status,
                data=user_dto.UserRegisterRequestDTO(**shared_valid_user.data()).model_dump(mode='json'),
            )
            assert registration.status_code == expected_status

            registration_response = registration.json()
            registration_parsed = user_dto.UserRegisterResponseDTO.model_validate(registration_response)

            assert registration_parsed.access is not None
            assert registration_parsed.refresh is not None

            shared_valid_user.refresh_token = registration_parsed.refresh
            shared_valid_user.access_token = registration_parsed.access

            assert mock_rabbitmq.called
            assert mock_kafka.called

            rabbit_args, rabbit_kwargs = mock_rabbitmq.call_args
            assert rabbit_kwargs.get('queue') == user_queues.USER_CREATE_QUEUE

            kafka_args, kafka_kwargs = mock_kafka.call_args
            assert kafka_kwargs.get('topic') == user_topics.UserTopics.USER_CREATE.value

            assert mock_send.called

    @pytest.mark.anyio
    async def test_access(self, async_client):
        # Verify access token is working from registration response

        expected_status = 200
        detail = await ApiClient(async_client).get(
            url=Endpoints().user(), headers={'Authorization': f'Bearer {shared_valid_user.access_token}'}
        )
        assert detail.status_code == expected_status

    @pytest.mark.anyio
    async def test_refresh(self, async_client):
        # Verify refresh token is working from registration response

        expected_status = 200
        refresh = await ApiClient(async_client).post(
            url=Endpoints().auth_refresh(role=auth_enums.AccessRoleEnum.USER.value),
            data=auth_dto.RefreshRequestDTO(refresh=shared_valid_user.refresh_token).model_dump(mode='json'),
        )
        assert refresh.status_code == expected_status

        refresh_response = refresh.json()
        refresh_parsed = auth_dto.RefreshResponseDTO.model_validate(refresh_response)

        shared_valid_user.access_token = refresh_parsed.access
        shared_valid_user.refresh_token = refresh_parsed.refresh

    @pytest.mark.anyio
    async def test_cleanup(self, async_client):
        # Delete test user
        expected_status = 204
        delete = await ApiClient(async_client).delete(
            url=Endpoints().user(),
            expected_status=expected_status,
            data=user_dto.UserDeleteRequestDTO(**shared_valid_user.data()).model_dump(mode='json'),
            headers={'Authorization': f'Bearer {shared_valid_user.access_token}'},
        )
        assert delete is not None
