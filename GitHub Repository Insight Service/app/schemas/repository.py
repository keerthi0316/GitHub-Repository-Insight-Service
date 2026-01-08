from pydantic import BaseModel, HttpUrl
from uuid import UUID
from datetime import datetime

class RepoCreateRequest(BaseModel):
    repo_url: HttpUrl

class RepoResponse(BaseModel):
    id: UUID
    owner: str
    name: str
    stars: int
    forks: int
    open_issues: int
    created_at: datetime
    updated_at: datetime

class RepoUpdateRequest(BaseModel):
    stars: int | None = None
    forks: int | None = None
