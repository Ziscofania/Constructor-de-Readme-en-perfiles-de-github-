from pydantic import BaseModel

class Repository(BaseModel):
    name: str
    description: str | None = None
    stars: int
    forks: int
    language: str | None = None
    url: str