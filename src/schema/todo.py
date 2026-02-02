from pydantic import BaseModel, UUID4 as uuid


class TodoBaseIn(BaseModel):
    title: str  
    description: str | None = None


class TodoBaseUpdate(TodoBaseIn):
    id: uuid
    title: str
    description: str | None = None