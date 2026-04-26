import pytest
import uuid
from sqlalchemy import event
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.pool import StaticPool
from core.orm.base_model import BaseModel
from core.orm.session_factory import SessionFactory

TEST_DB_URL = 'sqlite+aiosqlite:///:memory:'

if not hasattr(str, 'hex'):
    pass


def _sqlite_uuidv7():
    return str(uuid.uuid4())


@pytest.fixture(scope='session')
def test_engine():
    class UUIDStr(str):
        @property
        def hex(self):
            return self.replace('-', '')

    engine = create_async_engine(
        TEST_DB_URL, echo=False, future=True, poolclass=StaticPool, connect_args={'check_same_thread': False}
    )

    @event.listens_for(engine.sync_engine, 'connect')
    def register_sqlite_fixes(dbapi_connection, connection_record):
        dbapi_connection.create_function('uuidv7', 0, _sqlite_uuidv7)

        def convert_uuid(value):
            return UUIDStr(value.decode()) if isinstance(value, bytes) else UUIDStr(value)

        import sqlite3

        sqlite3.register_converter('GUID', convert_uuid)
        sqlite3.register_converter('UUID', convert_uuid)
        sqlite3.register_converter('uuid', convert_uuid)
        dbapi_connection.execute('PRAGMA native_alter_table=ON')

    return engine


@pytest.fixture(scope='session', autouse=True)
async def prepare_database(test_engine):
    factory = SessionFactory()
    factory._engine = test_engine
    factory._session_maker = async_sessionmaker(
        bind=test_engine,
        expire_on_commit=False,
        class_=AsyncSession,
    )

    async with test_engine.begin() as conn:
        await conn.run_sync(BaseModel.metadata.create_all)
    yield
    await test_engine.dispose()
