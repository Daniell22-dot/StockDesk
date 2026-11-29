import asyncio

import httpx

from stockdesk_backend.core.config import Settings
from stockdesk_backend.main import app


def test_health_returns_ok() -> None:
    async def request_health() -> httpx.Response:
        transport = httpx.ASGITransport(app=app)
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            return await client.get("/health")

    response = asyncio.run(request_health())

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_buni_credentials_load_from_environment_without_repr_leak(monkeypatch) -> None:
    monkeypatch.setenv("KCB_BUNI_CONSUMER_KEY", "local-test-key")
    monkeypatch.setenv("KCB_BUNI_CONSUMER_SECRET", "local-test-secret")

    settings = Settings(_env_file=None)

    assert settings.buni_consumer_key.get_secret_value() == "local-test-key"
    assert settings.buni_consumer_secret.get_secret_value() == "local-test-secret"
    assert "local-test-secret" not in repr(settings)
