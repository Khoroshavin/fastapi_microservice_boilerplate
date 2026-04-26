from pydantic import BaseModel, ConfigDict


class UserCreateDTO(BaseModel):
    model_config = ConfigDict(extra='ignore', from_attributes=True)
    email: str
