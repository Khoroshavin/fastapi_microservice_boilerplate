from loguru import logger

from domains.users.models import user_models
from app_msg_stream.dto.user import user_messaging_dto


class UserMessagingService:
    async def create_user_in(
        self,
        payload: user_messaging_dto.UserCreateDTO,
    ) -> bool:
        """
        Creates a new user from Messaging.
        """
        logger.debug('STARTED')

        is_user_exist = await user_models.User.first(
            email=payload.email,
        )
        logger.debug(f'is_user_exist: {is_user_exist}')

        if is_user_exist:
            return True

        return True
