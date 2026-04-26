import uuid

from sqlalchemy import (
    func,
    MetaData,
    DateTime,
)

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, declared_attr

from core.settings import orm_settings
from core.orm.helpers import to_snake_case, GUID


class BaseModel(DeclarativeBase):
    __abstract__ = True

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    # uid: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), server_default=func.uuidv7(), unique=True)
    # uid: Mapped[str] = mapped_column(String(36), server_default=func.uuidv7(), unique=True)
    uid: Mapped[uuid.UUID] = mapped_column(GUID(), server_default=func.uuidv7(), unique=True)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )

    metadata = MetaData(
        naming_convention=orm_settings.naming_convention,
    )

    @declared_attr
    def __tablename__(self) -> str:
        return f'app_{to_snake_case(self.__name__).lower()}s'

    def __str__(self) -> str:
        return f'{self.__class__.__name__}: {self.uid}'

    def __repr__(self) -> str:
        return f'{self.__class__.__name__}: {self.uid}'
