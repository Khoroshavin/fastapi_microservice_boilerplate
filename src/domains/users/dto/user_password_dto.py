from pydantic import BaseModel


class UserPasswordSetRequestDTO(BaseModel):
    password: str


class UserPasswordChangeRequestDTO(BaseModel):
    old_password: str
    new_password: str


class UserForgotVerifCodeRequestDTO(BaseModel):
    code: str


class UserVerifyRequestRequestDTO(BaseModel):
    id: str


class UserForgotSubmitRequestDTO(BaseModel):
    id: str
    code: str
    password: str
