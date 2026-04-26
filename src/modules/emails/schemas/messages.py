from typing import Optional

from pydantic import BaseModel, ConfigDict


class EmailMessageDTO(BaseModel):
    model_config = ConfigDict(extra='ignore', from_attributes=True)
    recipient_email: Optional[str] = None
    recipient_name: Optional[str] = None
    body_html: Optional[str] = 'No Content'
    body_text: Optional[str] = 'No Content'
    subject: Optional[str] = 'No Subject'
