from typing import Optional
from pydantic import BaseModel, ConfigDict, EmailStr


class AccessRequestDTO(BaseModel):
    model_config = ConfigDict(extra='ignore', from_attributes=True)
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    password: str


class AccessResponseDTO(BaseModel):
    access: str
    refresh: str


class RefreshRequestDTO(BaseModel):
    refresh: str


class RefreshResponseDTO(BaseModel):
    access: str
    refresh: str
