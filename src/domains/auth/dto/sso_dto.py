from typing import Optional
from pydantic import BaseModel, ConfigDict


class SSOResultDTO(BaseModel):
    model_config = ConfigDict(extra='ignore', from_attributes=True)
    is_success: bool
    email: Optional[str] = None
    is_email_verified: Optional[bool] = None
    name: Optional[str] = None
    surname: Optional[str] = None
    full_name: Optional[str] = None
    avatar: Optional[str] = None
    redirect_url: Optional[str] = None


class SSOLinkDTO(BaseModel):
    model_config = ConfigDict(extra='ignore', from_attributes=True)
    link: str
