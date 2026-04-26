from uuid import UUID
from typing import Optional, Dict, Any, List

from loguru import logger
from sqlalchemy import select, update, delete, func

from core.orm.session_factory import SessionFactory


class BaseRepo:
    @classmethod
    async def create(
        cls,
        payload: dict,
    ) -> Any | None:
        """
        Create a new record in the database
        """
        o: str = f'BaseRepo | create {cls}'

        try:
            async with SessionFactory().get_session() as session:
                entity = cls()

                for key, value in payload.items():
                    if hasattr(entity, key):
                        setattr(entity, key, value)

                session.add(entity)
                await session.commit()
                await session.refresh(entity)
                return entity
        except Exception as e:
            logger.error(f'{o} | {e}')
            return None

    @classmethod
    async def get_or_create(
        cls,
        get: Dict[str, Any],
        create: Dict[str, Any],
    ) -> Optional[Any]:
        """
        Get or create a record in the database
        """
        o: str = f'BaseRepo | get_or_create | {cls.__name__}'

        model = await cls.first(**get)

        if model:
            return model

        try:
            user_model = await cls.create(create)
            if user_model:
                return user_model

        except Exception as e:
            logger.error(f'{o} | {cls} creation failed | get: {get}, create: {create} | Error: {e}')

        return None

    @classmethod
    async def update(
        cls,
        model_uid: UUID,
        payload: Dict[str, Any],
    ) -> Optional[Any]:
        """
        Update a record in the database
        """
        o: str = f'BaseRepo | update | {cls.__name__}'

        if not hasattr(cls, 'uid'):
            logger.warning(f'{o} | {cls.__name__} has no attribute uid')
            return None

        if not payload:
            logger.debug(f'{o} |No update data provided')
            return None

        try:
            async with SessionFactory().get_session() as session:
                logger.debug(f'{o} | Updating object uid: {model_uid}, data: {payload}')

                stmt = (
                    update(cls)
                    .where(cls.uid == model_uid)
                    .values(**payload)
                    .execution_options(synchronize_session='fetch')
                )
                await session.execute(stmt)
                await session.commit()

                query = select(cls).where(cls.uid == model_uid)
                res = await session.execute(query)
                updated_entity = res.scalar_one_or_none()

                return updated_entity

        except Exception as e:
            logger.error(f'{o} | Error: {e}')
            return None

    @classmethod
    async def delete(cls, model_uid: UUID) -> bool:
        """
        Delete a record in the database
        """
        o: str = f'BaseRepo | delete | {cls.__name__}'

        if not hasattr(cls, 'uid'):
            logger.warning(f'{o} | no attribute uid')
            return False

        try:
            async with SessionFactory().get_session() as session:
                logger.debug(f'{o} | Deleting object uid: {model_uid}')

                stmt = delete(cls).where(cls.uid == model_uid)
                result = await session.execute(stmt)
                await session.commit()

                if result.rowcount == 0:
                    logger.debug(f'{o} | No object found uid: {model_uid}')
                    return False

                return True

        except Exception as e:
            logger.error(f'{o} | Error: {e}')
            return False

    @classmethod
    async def first(cls, **kwargs) -> Optional[Any]:
        """
        Get the first record matching the parameters
        """
        o: str = f'BaseRepo | first | {cls.__name__}'

        try:
            logger.debug(f'{o} | kwargs: {kwargs}')

            async with SessionFactory().get_session() as session:
                filters = [getattr(cls, key) == value for key, value in kwargs.items() if hasattr(cls, key)]

                if not filters:
                    logger.debug(f'{o} | No valid filter parameters provided, kwargs: {kwargs}')
                    return None

                query = select(cls).where(*filters).limit(1)
                result = await session.execute(query)
                return result.scalar_one_or_none()

        except Exception as e:
            logger.error(f'{o} | Error: {e}')
            return None

    @classmethod
    async def filter(
        cls,
        payload: Dict[str, Any],
    ) -> List[Any]:
        """
        Filter records in the database
        """
        o: str = f'BaseRepo | filter | {cls.__name__}'

        try:
            async with SessionFactory().get_session() as session:
                logger.debug(f'{o} | Filter parameters, payload: {payload}')

                filters = []
                for key, value in payload.items():
                    if hasattr(cls, key):
                        filters.append(getattr(cls, key) == value)
                    else:
                        logger.debug(f'{o} | Skipping invalid filter field: {key}')

                query = select(cls).where(*filters)
                res = await session.execute(query)
                results = res.scalars().all()
                return results

        except Exception as e:
            logger.error(f'{o} | Error: {e}')
            return []

    @classmethod
    async def all(cls) -> list:
        """
        Get all records
        """
        o: str = f'BaseRepo | all {cls}'

        try:
            async with SessionFactory().get_session() as session:
                query = select(cls)
                res = await session.execute(query)
                results = res.scalars().all()
                return results
        except Exception as e:
            logger.error(f'{o} | Error: {e}')
            return []

    @classmethod
    async def paginated_offset(cls, page: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        Get records paginated
        """
        o: str = f'BaseRepo | paginated offset | {cls.__name__}'

        page = max(page, 1)
        page_size = max(page_size, 1)

        try:
            async with SessionFactory().get_session() as session:
                total_stmt = select(func.count()).select_from(cls)
                total_result = await session.execute(total_stmt)
                total = total_result.scalar() or 0

                offset = (page - 1) * page_size
                data_stmt = select(cls).order_by(cls.id).offset(offset).limit(page_size)
                data_result = await session.execute(data_stmt)
                results = data_result.scalars().all()

                has_next = (page * page_size) < total
                has_previous = page > 1

                return {
                    'results': results,
                    'total': total,
                    'has_next': has_next,
                    'has_previous': has_previous,
                    'page': page,
                    'page_size': page_size,
                }

        except Exception as e:
            logger.error(f'{o} | Error: {e}')
            return {
                'results': [],
                'total': 0,
                'has_next': False,
                'has_previous': False,
                'page': page,
                'page_size': page_size,
            }
