from pydantic import BaseModel, field_validator
import re
class EmailRequest(BaseModel):
    subject: str
    body: str

    @field_validator("subject", "body", mode="before")
    @classmethod
    def clean_text(cls, v): 
        if isinstance(v, str):
            # Remove illegal ASCII control characters
            v = re.sub(r"[\x00-\x08\x0B\x0C\x0E-\x1F]", "", v)
        return v
