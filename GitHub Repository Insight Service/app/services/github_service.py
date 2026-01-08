import httpx
from fastapi import HTTPException
from app.core.config import settings

async def fetch_repo(owner: str, repo: str) -> dict:
    url = f"{settings.GITHUB_API_BASE}/repos/{owner}/{repo}"

    async with httpx.AsyncClient(timeout=10, follow_redirects=True) as client:
        response = await client.get(url, headers=headers)

    if response.status_code != 200:
        raise HTTPException(status_code=503, detail="GitHub API unavailable")

    return response.json()
