from pydantic import BaseModel, UUID4 as uuid


class TodoBaseIn(BaseModel):
    title: str  
    description: str | None = None