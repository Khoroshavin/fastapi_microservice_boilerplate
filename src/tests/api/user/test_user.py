import pytest

from domains.users.dto import user_dto

from tests.api.endpoints import Endpoints
from tests.api.api_client import ApiClient
from tests.api.user import entities as user_entities


shared_user_entity = user_entities.UserEntity()


class TestUser:
    """Test for user registration, detail, update and delete"""

    @pytest.mark.anyio
    async def test_registration_without_password(
        self, async_client, mock_rabbitmq, mock_kafka, mock_tasks_send_verification_email
    ):
        """Test for registration with email"""

        user = user_entities.UserEntity()

        # Register user without password
        data = user_dto.UserRegisterRequestDTO(**user.data_without_password()).model_dump()

        expected_status = 201

        res = await ApiClient(async_client).post(
            url=Endpoints().user(),
            expected_status=expected_status,
            data=data,
        )
        assert res.status_code == expected_status

        response = res.json()
        parsed_response: user_dto.UserRegisterResponseDTO = user_dto.UserRegisterResponseDTO.model_validate(response)

        assert parsed_response.access is not None
        assert parsed_response.refresh is not None

        user.access_token = parsed_response.access
        user.refresh_token = parsed_response.refresh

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
    async def test_registration_with_password(
        self, async_client, mock_rabbitmq, mock_kafka, mock_tasks_send_verification_email
    ):
        """Test for registration with email"""

        data = user_dto.UserRegisterRequestDTO(**shared_user_entity.data()).model_dump()

        expected_status = 201

        res = await ApiClient(async_client).post(
            url=Endpoints().user(),
            expected_status=expected_status,
            data=data,
        )
        assert res.status_code == expected_status

        response = res.json()
        parsed_response: user_dto.UserRegisterResponseDTO = user_dto.UserRegisterResponseDTO.model_validate(response)

        assert parsed_response.access is not None
        assert parsed_response.refresh is not None

        shared_user_entity.access_token = parsed_response.access
        shared_user_entity.refresh_token = parsed_response.refresh

    @pytest.mark.anyio
    async def test_detail(self, async_client):
        """Test for user detail"""

        headers = {'Authorization': f'Bearer {shared_user_entity.access_token}'}

        expected_status = 200

        res = await ApiClient(async_client).get(url=Endpoints().user(), headers=headers)
        assert res.status_code == expected_status
        response = res.json()

        response: user_dto.UserDetailResponseDTO = user_dto.UserDetailResponseDTO.model_validate(response)

        assert response.uid is not None
        assert response.email == shared_user_entity.email
        assert response.name == shared_user_entity.name
        assert response.surname == shared_user_entity.surname
        assert response.phone == shared_user_entity.phone

    @pytest.mark.anyio
    async def test_update(self, async_client):
        """Test for user update"""

        headers = {'Authorization': f'Bearer {shared_user_entity.access_token}'}

        update_user = user_entities.UserEntity()

        data = user_dto.UserUpdateRequestDTO(**update_user.data()).model_dump(mode='json')

        expected_status = 200
        res = await ApiClient(async_client).patch(
            url=Endpoints().user(),
            data=data,
            headers=headers,
        )
        assert res.status_code == expected_status

        response = res.json()
        parsed_response: user_dto.ResponseMessageDTO = user_dto.ResponseMessageDTO.model_validate(response)

        assert parsed_response.detail is not None

    @pytest.mark.anyio
    async def test_detail_after_update(self, async_client):
        """Test for user detail after update"""

        headers = {'Authorization': f'Bearer {shared_user_entity.access_token}'}

        expected_status = 200
        res = await ApiClient(async_client).get(url=Endpoints().user(), headers=headers)
        assert res is not None

        response = res.json()

        assert res.status_code == expected_status

        parsed_response: user_dto.UserDetailResponseDTO = user_dto.UserDetailResponseDTO.model_validate(response)

        assert parsed_response.uid is not None
        assert parsed_response.email != shared_user_entity.email
        assert parsed_response.name != shared_user_entity.name
        assert parsed_response.surname != shared_user_entity.surname
        assert parsed_response.phone != shared_user_entity.phone

    @pytest.mark.anyio
    async def test_delete_with_password(self, async_client):
        """Test for user account delete"""

        headers = {'Authorization': f'Bearer {shared_user_entity.access_token}'}

        data = user_dto.UserDeleteRequestDTO(
            **shared_user_entity.data(),
        ).model_dump(mode='json')

        expected_status = 204
        res = await ApiClient(async_client).delete(
            url=Endpoints().user(),
            expected_status=expected_status,
            headers=headers,
            data=data,
        )
        assert res.status_code == expected_status

    @pytest.mark.anyio
    async def test_detail_after_delete(self, async_client):
        """Test for user detail after update"""

        headers = {'Authorization': f'Bearer {shared_user_entity.access_token}'}

        expected_status = 401
        res = await ApiClient(async_client).get(
            url=Endpoints().user(),
            expected_status=expected_status,
            headers=headers,
        )

        assert res.status_code == expected_status
