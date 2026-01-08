import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_create_invalid_repo():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post("/repositories", json={"repo_url": "https://x.com"})
        assert response.status_code == 422
