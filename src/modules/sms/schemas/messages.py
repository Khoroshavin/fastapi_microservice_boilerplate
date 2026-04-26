from typing import Optional

from pydantic import BaseModel, ConfigDict


class SmsMessage(BaseModel):
    model_config = ConfigDict(extra='ignore', from_attributes=True)
    recipient: Optional[str] = None
    body: Optional[str] = None
