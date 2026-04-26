from typing import Optional, List

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env')

    APP_VERSION: Optional[str] = '0.0.0'

    IS_DEBUG: bool = False
    PROJECT_NAME: Optional[str] = 'No project name'
    PROJECT_DESCRIPTION: Optional[str] = 'No project description'
    PROJECT_SUMMARY: Optional[str] = 'No project summary'

    ENVIRONMENT: Optional[str] = 'DEVELOPMENT'
    IS_DEVELOPMENT: Optional[bool] = False
    IS_STAGING: Optional[bool] = False
    IS_PRODUCTION: Optional[bool] = False

    BACKEND_DOMAIN: Optional[str] = 'http://0.0.0.0:8000'
    BACKEND_DOMAIN_ADMIN: Optional[str] = 'http://0.0.0.0:8001'

    FRONTEND_DOMAIN: Optional[str] = 'http://0.0.0.0:3000'
    FRONTEND_HOST: Optional[str] = 'http://0.0.0.0:3000'

    SWAGGER_URL: Optional[str] = '/api/swagger/'
    REDOC_URL: Optional[str] = '/api/redoc/'

    TIME_ZONE: Optional[str] = 'Europe/Prague'

    SECRET_KEY: str

    CORS_ORIGINS: str

    # CONTACTS
    CONTACT_NAME: Optional[str] = 'example.com'
    CONTACT_URL: Optional[str] = 'https://example.com'
    CONTACT_EMAIL: Optional[str] = 'info@example.com'

    # SENTRY
    SENTRY_DSN: Optional[str] = None

    # GOOGLE
    # GOOGLE_APPLICATION_CREDENTIALS: str = '/app/service-account-file.json'

    # STORAGES
    # BUCKET_MEDIA: Optional[str] = 'media'

    BUCKET_MEDIA: str = 'media'
    MAX_SIZE_MB: int = 5
    AVATAR_ALLOWED_TYPES: list[str] = ['image/jpeg', 'image/png']


settings = Settings()


class RateLimiterSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env')
    RATE_LIMITER_IS_ACTIVE: Optional[bool] = False
    RATE_LIMITER_LIMIT: Optional[int] = 30
    RATE_LIMITER_TIME_WINDOW: Optional[int] = 60


rate_limiter_settings = RateLimiterSettings()


class AdminSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env')

    ADMIN_IS_DEBUG: Optional[bool] = False
    ADMIN_ALLOWED_HOSTS: Optional[str] = None


admin_settings = AdminSettings()


class MailSettings(BaseSettings):
    MAIL_COMPANY_NAME: str = 'MAIL_COMPANY_NAME'


mail_settings = MailSettings()


class SmtpSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')
    SMTP_FROM: Optional[str] = ''
    SMTP_USER: Optional[str] = ''
    SMTP_PASSWORD: Optional[str] = ''
    SMTP_SERVER: Optional[str] = 'smtp.gmail.com'
    SMTP_PORT: Optional[int] = 587


smtp_settings = SmtpSettings()


class SendgridSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')
    SENDGRID_API_KEY: Optional[str] = None
    SENDGRID_FROM: Optional[str] = None


sendgrid_settings = SendgridSettings()


class MailersendSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')
    MAILERSEND_API_KEY: Optional[str] = None
    MAILERSEND_FROM_EMAIL: Optional[str] = None
    MAILERSEND_FROM_PHONE: Optional[str] = None


mailersend_settings = MailersendSettings()


class ElasticEmail(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')
    ELASTICEMAIL_API_KEY: Optional[str] = None
    ELASTICEMAIL_FROM: Optional[str] = None


elasticemail_settings = ElasticEmail()


class ResendEmail(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')
    RESEND_API_KEY: Optional[str] = None
    RESEND_FROM: Optional[str] = None


resend_settings = ResendEmail()


class JWTSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')
    JWT_ACCESS_EXPIRATION: Optional[int] = 24  # in hours
    JWT_REFRESH_EXPIRATION: Optional[int] = 720  # in hours
    JWT_ALGORITHM: Optional[str] = 'HS256'
    JWT_SECRET_KEY: Optional[str] = 'JWT_SECRET_KEY'  # openssl rand -hex 32


jwt_settings = JWTSettings()


class ORMSettings(BaseSettings):
    pool_size: int = 20
    max_overflow: int = 5
    echo: bool = False

    naming_convention: dict[str, str] = {
        'ix': 'ix_%(column_0_label)s',
        'uq': 'uq_%(table_name)s_%(column_0_N_name)s',
        'ck': 'ck_%(table_name)s_%(constraint_name)s',
        'fk': 'fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s',
        'pk': 'pk_%(table_name)s',
    }

    skip_tables: List[str] = ['django_*', 'auth_*', 'contenttypes_*', 'sessions_*', 'users_adminusers*']


orm_settings = ORMSettings()


class PostgresSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')

    POSTGRES_DRIVER: Optional[str] = 'postgresql'
    POSTGRES_DRIVER_ASYNC: Optional[str] = 'postgresql+asyncpg'

    POSTGRES_HOST: str
    POSTGRES_PORT: int
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str

    PGBOUNCER_PORT: int
    PGBOUNCER_HOST: str

    POOL_SIZE: Optional[int] = 20
    MAX_OVERFLOW: Optional[int] = 5

    @property
    def DSN(self) -> str:
        return f'{self.POSTGRES_DRIVER}://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.PGBOUNCER_HOST}:{self.PGBOUNCER_PORT}/{self.POSTGRES_DB}'

    @property
    def DSN_ASYNC(self) -> str:
        return f'{self.POSTGRES_DRIVER_ASYNC}://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.PGBOUNCER_HOST}:{self.PGBOUNCER_PORT}/{self.POSTGRES_DB}'


postgres_settings = PostgresSettings()


class RedisSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')
    REDIS_PASSWORD: Optional[str] = 'REDIS_PASSWORD'
    REDIS_HOST: str
    REDIS_PORT: str
    REDIS_DB: str = '1'
    REDIS_DB_WORKER: str = '2'

    @property
    def DSN(self) -> str:
        if self.REDIS_PASSWORD:
            return f'redis://:{self.REDIS_PASSWORD}@{self.REDIS_HOST}:{self.REDIS_PORT}/{self.REDIS_DB}'
        return f'redis://{self.REDIS_HOST}:{self.REDIS_PORT}/{self.REDIS_DB}'

    @property
    def DSN_WORKER(self) -> str:
        if self.REDIS_PASSWORD:
            return f'redis://:{self.REDIS_PASSWORD}@{self.REDIS_HOST}:{self.REDIS_PORT}/{self.REDIS_DB_WORKER}'
        return f'redis://{self.REDIS_HOST}:{self.REDIS_PORT}/{self.REDIS_DB_WORKER}'


redis_settings = RedisSettings()


class RabbitMQSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')
    RABBITMQ_HOST: Optional[str] = 'rabbitmq'
    RABBITMQ_PORT: Optional[str] = '5672'
    RABBITMQ_USER: Optional[str] = 'RABBITMQ_USER'
    RABBITMQ_PASSWORD: Optional[str] = 'RABBITMQ_PASSWORD'

    @property
    def DSN(self) -> str:
        return f'amqp://{self.RABBITMQ_USER}:{self.RABBITMQ_PASSWORD}@{self.RABBITMQ_HOST}:{self.RABBITMQ_PORT}'


rabbitmq_settings = RabbitMQSettings()


class TwilioSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')
    TWILIO_ACCOUNT_SID: Optional[str] = None
    TWILIO_AUTH_TOKEN: Optional[str] = None
    TWILIO_NUMBER_FROM: Optional[str] = None


twilio_settings = TwilioSettings()


class SSOGoogleSettings(BaseSettings):
    """
    SSO Google settings for OAuth2 authentication.
    """

    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')

    SSO_GOOGLE_CLIENT_ID: Optional[str] = ''
    SSO_GOOGLE_CLIENT_SECRET: Optional[str] = ''
    SSO_GOOGLE_CALLBACK_URL: Optional[str] = 'sso/callback/web/google/'
    SSO_GOOGLE_TOKEN_URL: Optional[str] = 'https://oauth2.googleapis.com/token'


sso_google_settings = SSOGoogleSettings()


class StripeSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')

    STRIPE_API_KEY: Optional[str] = None
    STRIPE_WEBHOOK_SECRET: Optional[str] = None
    DEFAULT_CURRENCY: Optional[str] = 'usd'


stripe_settings = StripeSettings()


class UserKafkaSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')

    CREDENTIALS_PATH: Optional[str] = None
    KAFKA_USERNAME: Optional[str] = 'KAFKA_USERNAME'
    KAFKA_PASSWORD: Optional[str] = 'KAFKA_PASSWORD'
    KAFKA_DOMAIN: Optional[str] = 'kafka'
    KAFKA_PORT: Optional[str] = '9092'
    SECURITY_PROTOCOL: str = 'SASL_PLAINTEXT'

    @property
    def DSN(self) -> str:
        return f'{self.KAFKA_DOMAIN}:{self.KAFKA_PORT}'


user_kafka_settings = UserKafkaSettings()


class UserRabbitMQSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')
    RABBITMQ_HOST: Optional[str] = 'rabbitmq'
    RABBITMQ_PORT: Optional[str] = '5672'
    RABBITMQ_USER: Optional[str] = 'RABBITMQ_USER'
    RABBITMQ_PASSWORD: Optional[str] = 'RABBITMQ_PASSWORD'

    @property
    def DSN(self) -> str:
        return f'amqp://{self.RABBITMQ_USER}:{self.RABBITMQ_PASSWORD}@{self.RABBITMQ_HOST}:{self.RABBITMQ_PORT}'


user_rabbit_settings = UserRabbitMQSettings()


class WorkerSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')
    broker_url: str = rabbitmq_settings.DSN
    result_backend: str = redis_settings.DSN_WORKER
    enable_utc: bool = True
    timezone: str = settings.TIME_ZONE
    broker_connection_retry: bool = True
    broker_connection_retry_on_startup: bool = True
    broker_heartbeat: int = 30
    broker_connection_timeout: int = 30
    broker_pool_limit: Optional[int] = None

    result_serializer: str = 'json'
    result_accept_content: list[str] = ['application/json']
    result_expires: int = 60 * 60 * 24  # 24 hours
    result_persistent: bool = False
    result_backend_transport_options: dict = {
        'retry_on_timeout': True,
        'socket_timeout': 30,
        'socket_connect_timeout': 30,
    }

    broker_transport_options: dict = {
        'max_retries': 3,
        'interval_start': 0,
        'interval_step': 0.2,
        'interval_max': 0.5,
    }

    task_track_started: bool = True
    worker_hijack_root_logger: bool = True
    worker_send_task_events: bool = True
    task_send_sent_event: bool = True
    task_acks_late: bool = True
    task_reject_on_worker_lost: bool = True
    worker_prefetch_multiplier: int = 1
    worker_log_format: str = '%(levelname)s  %(asctime)s  %(message)s'
    worker_task_log_format: str = '%(levelname)s  %(asctime)s  %(task_name)s  %(message)s'


worker_settings = WorkerSettings()
