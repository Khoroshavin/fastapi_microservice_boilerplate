from sqlalchemy import text

from loguru import logger
from core.orm.session_factory import SessionFactory
from infra.database.redis import Redis


class Health:
    def __init__(self):
        self.service: str = 'Health'

    async def redis(self) -> bool:
        o: str = f'{self.service} | redis'
        try:
            r: Redis = Redis()
            await r.client.ping()
            return True
        except Exception as e:
            logger.critical(f'{o} | connection error | ERROR: {e}')
            return False

    async def postgres(self) -> bool:
        o: str = f'{self.service} | postgres'

        try:
            async with SessionFactory().get_session() as session:
                await session.execute(text('SELECT 1'))
                await session.close()
            return True
        except Exception as e:
            logger.critical(f'{o} | connection error | ERROR: {e}')
            return False

    async def check(self) -> bool:
        return all(
            {
                'redis': await self.redis(),
                'postgres': await self.postgres(),
            }
        )
