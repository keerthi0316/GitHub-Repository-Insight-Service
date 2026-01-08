from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select
from uuid import UUID
from app.core.database import get_session
from app.models.repository import Repository
from app.schemas.repository import (
    RepoCreateRequest,
    RepoResponse,
    RepoUpdateRequest
)
from app.services.github_service import fetch_repo
from datetime import datetime

router = APIRouter()

@router.post("/repositories", response_model=RepoResponse, status_code=201)
async def create_repo(
    payload: RepoCreateRequest,
    session: AsyncSession = Depends(get_session)
):
    try:
        owner, name = payload.repo_url.path.strip("/").split("/")[-2:]
    except ValueError:
        raise HTTPException(status_code=422, detail="Invalid GitHub URL")

    data = await fetch_repo(owner, name)

    repo = Repository(
        owner=owner,
        name=name,
        stars=data["stargazers_count"],
        forks=data["forks_count"],
        open_issues=data["open_issues_count"],
        created_at=datetime.fromisoformat(data["created_at"].replace("Z", "")),
        updated_at=datetime.utcnow(),
    )

    session.add(repo)
    await session.commit()
    await session.refresh(repo)
    return repo

@router.get("/repositories/{repo_id}", response_model=RepoResponse)
async def get_repo(repo_id: UUID, session: AsyncSession = Depends(get_session)):
    repo = await session.get(Repository, repo_id)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    return repo

@router.put("/repositories/{repo_id}", response_model=RepoResponse)
async def update_repo(
    repo_id: UUID,
    payload: RepoUpdateRequest,
    session: AsyncSession = Depends(get_session)
):
    repo = await session.get(Repository, repo_id)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")

    if payload.stars is not None:
        repo.stars = payload.stars
    if payload.forks is not None:
        repo.forks = payload.forks

    repo.updated_at = datetime.utcnow()
    await session.commit()
    await session.refresh(repo)
    return repo

@router.delete("/repositories/{repo_id}", status_code=204)
async def delete_repo(repo_id: UUID, session: AsyncSession = Depends(get_session)):
    repo = await session.get(Repository, repo_id)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")

    await session.delete(repo)
    await session.commit()
