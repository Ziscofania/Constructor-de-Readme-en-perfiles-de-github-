from pydantic import BaseModel

class PreviewRequest(BaseModel):
    token: str