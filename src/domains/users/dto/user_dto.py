from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, EmailStr
from typing import Optional, List


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    name: Optional[str] = None
    surname: Optional[str] = None
    phone: Optional[str] = None
    is_email_verified: Optional[bool] = None
    is_phone_verified: Optional[bool] = None


class ResponseMessageDTO(BaseModel):
    detail: str


class UserRegisterRequestDTO(BaseModel):
    model_config = ConfigDict(extra='ignore', from_attributes=True)
    email: EmailStr = Field(..., min_length=5, max_length=32)
    password: Optional[str] = None
    name: str
    surname: str
    phone: Optional[str] = None


class UserDeleteRequestDTO(BaseModel):
    model_config = ConfigDict(extra='ignore', from_attributes=True)
    password: Optional[str] = None


class UserAuthRequestDTO(BaseModel):
    email: EmailStr
    password: str


class UserRegisterResponseDTO(BaseModel):
    access: str
    refresh: str


class UserDetailResponseDTO(BaseModel):
    model_config = ConfigDict(extra='ignore', from_attributes=True)
    uid: UUID
    email: Optional[str] = None
    is_email_verified: Optional[bool] = None
    phone: Optional[str] = None
    is_phone_verified: Optional[bool] = None
    name: Optional[str] = None
    surname: Optional[str] = None
    avatar_url: Optional[str] = None


class UserUpdateRequestDTO(BaseModel):
    model_config = ConfigDict(extra='ignore', from_attributes=True)
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    name: Optional[str] = None
    surname: Optional[str] = None


class UserListResponseDTO(BaseModel):
    page: int
    page_size: int
    total: int
    has_next: bool
    has_previous: bool
    results: List[UserDetailResponseDTO] = []


class AvatarUploadResponseDTO(BaseModel):
    avatar_url: str


class AvatarDeleteResponseDTO(BaseModel):
    detail: str
