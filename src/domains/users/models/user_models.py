from core.orm.base_model import BaseModel

from sqlalchemy import Boolean, String
from sqlalchemy.orm import Mapped, mapped_column

from domains.users.repos.user_repo import UserRepo


class User(BaseModel, UserRepo):
    __tablename__ = 'app_users'

    email: Mapped[str] = mapped_column(String(32), unique=True)
    is_email_verified: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    password: Mapped[str | None] = mapped_column(String(64), nullable=True)
    phone: Mapped[str | None] = mapped_column(String(16), nullable=True)
    is_phone_verified: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    name: Mapped[str | None] = mapped_column(String(16), nullable=True)
    surname: Mapped[str | None] = mapped_column(String(16), nullable=True)
    avatar_url: Mapped[str | None] = mapped_column(String(512), nullable=True)
