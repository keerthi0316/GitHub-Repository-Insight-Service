from sqlmodel import SQLModel, Field
from uuid import UUID, uuid4
from datetime import datetime

class Repository(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    owner: str
    name: str
    stars: int
    forks: int
    open_issues: int
    created_at: datetime
    updated_at: datetime
