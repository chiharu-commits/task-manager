from pydantic import BaseModel
import uuid
from datetime import datetime, timezone

class TaskCreate(BaseModel):
    title: str

class Task(BaseModel):
    id: str
    title: str
    done: bool = False
    created_at: str

    @classmethod
    def new(cls, title: str) -> "Task":
        return cls(
            id=str(uuid.uuid4()),
            title=title,
            created_at=datetime.now(timezone.utc).isoformat(),
        )
