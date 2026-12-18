from pydantic import BaseModel, Field, ConfigDict
from uuid import uuid4, UUID

class TaskCreate(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    title: str
    description: str | None = None
    completed: bool = False

class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID = Field(default_factory=uuid4)
    title: str
    description: str | None = None
    completed: bool

class TaskUpdate(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    title: str | None = None
    description: str | None = None
    completed: bool | None = None
