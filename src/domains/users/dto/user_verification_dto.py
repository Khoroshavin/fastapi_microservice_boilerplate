from pydantic import BaseModel


class ResponseMessageDTO(BaseModel):
    detail: str


class UserVerifyCodeRequestDTO(BaseModel):
    code: str


class UserVerifyRequestRequestDTO(BaseModel):
    id: str


class UserVerifySubmitRequestDTO(BaseModel):
    id: str
    code: str


class UserVerifyPhoneRequestSubmitDTO(BaseModel):
    phone: str
    code: str
