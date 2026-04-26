from enum import Enum

from pydantic import BaseModel, field_validator
from typing import Optional, List, Dict

from firebase_admin import initialize_app
from firebase_admin import messaging
from firebase_admin.exceptions import FirebaseError

from loguru import logger


class PushType(str, Enum):
    DEFAULT = 'default'


class PushTopic(str, Enum):
    DEFAULT = 'default'


class MsgBase(BaseModel):
    title: str
    body: str

    TITLE_MAX_LENGTH: int = 240
    BODY_MAX_LENGTH: int = 300

    @field_validator('title')
    @classmethod
    def truncate_title(cls, value: str) -> str:
        if len(value) > cls.TITLE_MAX_LENGTH:
            return value[: cls.TITLE_MAX_LENGTH - 3] + '...'
        return value

    @field_validator('body')
    @classmethod
    def truncate_body(cls, value: str) -> str:
        if len(value) > cls.BODY_MAX_LENGTH:
            return value[: cls.BODY_MAX_LENGTH - 3] + '...'
        return value


class MsgSchema(BaseModel):
    push_id: str
    data: Optional[dict] = {}


class PushSchema(MsgBase):
    image: Optional[str] = ''


class MulticastMsgSchema(MsgBase):
    data: Optional[dict] = {}
    tokens: List[str] = []


class MulticastMsgResultItem(BaseModel):
    token: str
    success: bool
    error: Optional[str] = None


class MulticastMsgResult(BaseModel):
    success_count: int
    failure_count: int
    tokens_failed: List[Optional[MulticastMsgResultItem]] = []


class TopicMsgSchema(MsgBase):
    topic: PushTopic
    image: Optional[str] = ''
    data: Optional[dict] = {}


push_app = initialize_app()


class FirePush:
    # DOCS:     https://github.com/firebase/firebase-admin-python/blob/master/snippets/messaging/cloud_messaging.py
    # REQUIRED: /src/service-account-file.json

    def __init__(self):
        self.service: str = 'FirePush'

    @staticmethod
    def _add_defaults(data: Optional[Dict[str, str]]) -> Dict[str, str]:
        """Add a default data payload if not already present."""
        data = data or {}

        if 'click_action' not in data:
            data['click_action'] = 'FLUTTER_NOTIFICATION_CLICK'

        if 'type' not in data:
            data['type'] = PushType.DEFAULT

        return data

    def send_push(self, push_schema: PushSchema):
        """Send a message with notification payload."""
        o: str = f'{self.service} send_push'
        push_schema.data = self._add_defaults(push_schema.data)

        try:
            message: messaging.Message = messaging.Message(
                token=push_schema.push_id,
                notification=messaging.Notification(
                    title=push_schema.title,
                    body=push_schema.body,
                ),
                data=push_schema.data,
                android=messaging.AndroidConfig(
                    priority='high',
                    notification=messaging.AndroidNotification(
                        image=push_schema.image,
                    ),
                ),
                apns=messaging.APNSConfig(
                    payload=messaging.APNSPayload(
                        aps=messaging.Aps(
                            priority=5,
                            mutable_content=True,
                        ),
                        fcm_options=messaging.APNSFCMOptions(
                            image=push_schema.image,
                        ),
                    ),
                    headers={'mutable-content': '1'},
                ),
            )
            messaging.send(message)
        except FirebaseError as e:
            logger.error(f'{o} | FirebaseError: {e.code}', {'error': str(e), 'code': e.code})
        except Exception as e:
            logger.error(f'{o} | Unhandled Error: {e}')
            return

    def send_msg(self, msg_schema: MsgSchema):
        """Send a message without notification payload."""
        o: str = f'{self.service} send_msg'

        msg_schema.data = self._add_defaults(msg_schema.data)

        message: messaging.Message = messaging.Message(token=msg_schema.push_id, data=msg_schema.data)
        try:
            messaging.send(message)
        except FirebaseError as e:
            logger.error(f'{o} | FirebaseError: {e.code}', {'error': str(e), 'code': e.code})
        except Exception as e:
            logger.error(f'{o} | Unhandled Error: {e}')
            return

    def send_multicast_push(self, multicast_msg_schema: MulticastMsgSchema) -> MulticastMsgResult:
        """Send a same message to multiple devices."""
        o: str = f'{self.service} send_multicast_message'

        result: MulticastMsgResult = MulticastMsgResult(success_count=0, failure_count=0, tokens_failed=[])

        if not multicast_msg_schema.tokens:
            logger.warning(f'{o} | no tokens provided')
            return result

        if len(multicast_msg_schema.tokens) > 500:
            logger.warning(f'{o} | too much tokens ({len(multicast_msg_schema.tokens)}), limit is: 500')
            return result

        multicast_msg_schema.data = self._add_defaults(multicast_msg_schema.data)

        try:
            response: messaging.BatchResponse = messaging.send_each_for_multicast(
                messaging.MulticastMessage(
                    notification=messaging.Notification(
                        title=multicast_msg_schema.title,
                        body=multicast_msg_schema.body,
                    ),
                    data=multicast_msg_schema.data,
                    tokens=multicast_msg_schema.tokens,
                )
            )

            result.success_count = response.success_count

            if response.failure_count > 0:
                result.failure_count = response.failure_count

                for idx, resp in enumerate(response.responses):
                    if not resp.success:
                        error: str = str(resp.exception) if resp.exception else 'unknown error'
                        result.tokens_failed.append(
                            MulticastMsgResultItem(
                                success=False,
                                token=multicast_msg_schema.tokens[idx],
                                error=error,
                            )
                        )

        except FirebaseError as e:
            logger.error(f'{o} | FirebaseError: {e.code}', {'error': str(e), 'code': e.code})
        except Exception as e:
            logger.error(f'{o} | Unhandled Error: {e}')

        return result

    def topic_subscribe(self, tokens: list, topic: str) -> bool:
        """Subscribe tokens to a topic"""
        o: str = f'{self.service} topic_subscribe'

        try:
            response = messaging.subscribe_to_topic(tokens, topic)

            for error in response.errors if response and response.errors else []:
                logger.warning(
                    f'{o} | Failed',
                    {
                        'index': error.index,
                        'reason': error.reason,
                        'token': tokens[error.index] if error.index < len(tokens) else None,
                    },
                )
            return True
        except FirebaseError as e:
            logger.error(f'{o} | FirebaseError: {e.code}', {'error': str(e), 'code': e.code})
            return False
        except Exception as e:
            logger.error(f'{o} | Unhandled Error: {e}')
            return False

    def topic_unsubscribe(self, tokens: list, topic: str) -> bool:
        """Unsubscribe tokens from a topic"""
        o: str = f'{self.service} topic_unsubscribe'
        try:
            response = messaging.unsubscribe_from_topic(tokens, topic)
            for error in response.errors if response and response.errors else []:
                logger.warning(
                    f'{o} | Failed',
                    {
                        'index': error.index,
                        'reason': error.reason,
                        'token': tokens[error.index] if error.index < len(tokens) else None,
                    },
                )
            return True
        except FirebaseError as e:
            logger.error(f'{o} | FirebaseError: {e.code}', {'error': str(e), 'code': e.code})
            return False
        except Exception as e:
            logger.error(f'{o} | Unhandled Error: {e}')
            return False

    def send_topic_push(self, topic_msg_schema: TopicMsgSchema) -> bool:
        """Send push to topic"""

        o: str = f'{self.service} send_topic'

        topic_msg_schema.data = self._add_defaults(topic_msg_schema.data)

        message = messaging.Message(
            topic=topic_msg_schema.topic,
            notification=messaging.Notification(
                title=topic_msg_schema.title,
                body=topic_msg_schema.body,
                image=topic_msg_schema.image,
            ),
            apns=messaging.APNSConfig(
                payload=messaging.APNSPayload(
                    aps=messaging.Aps(
                        mutable_content=1,
                    )
                ),
                fcm_options=messaging.APNSFCMOptions(
                    image=topic_msg_schema.push.image,
                ),
                headers={'apns-priority': '5'},
            ),
            android=messaging.AndroidConfig(
                priority='high',
                notification=messaging.AndroidNotification(
                    image=topic_msg_schema.push.image,
                ),
            ),
            data=topic_msg_schema.data,
        )

        try:
            _response = messaging.send(message)
            return True
        except FirebaseError as e:
            logger.error(f'{o} | FirebaseError: {e.code}', {'error': str(e), 'code': e.code})
            return False
        except Exception as e:
            logger.error(f'{o} | Unhandled Error: {e}')
            return False
