import pytest
from app.services.github_service import fetch_repo

@pytest.mark.asyncio
async def test_fetch_repo_failure(monkeypatch):
    async def mock_get(*args, **kwargs):
        class MockResponse:
            status_code = 500
        return MockResponse()

    monkeypatch.setattr("httpx.AsyncClient.get", mock_get)

    with pytest.raises(Exception):
        await fetch_repo("x", "y")
