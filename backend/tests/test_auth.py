import pytest
from httpx import AsyncClient
from backend.tests.conftest import app, client, test_user

async def test_register(client: AsyncClient):
    response = await client.post(
        "/api/v1/auth/register",
        json={"email": "newuser@example.com", "password": "password123"}
    )
    assert response.status_code == 200
    data = response.json()
    assert 'id' in data
    assert 'email' in data
    assert 'token' in data

async def test_login(client: AsyncClient, test_user):
    response = await client.post(
        "/api/v1/auth/login",
        json={"email": "test@example.com", "password": "password123"}
    )
    assert response.status_code == 200
    data = response.json()
    assert 'token' in data

async def test_me(client: AsyncClient, test_user):
    headers = {"Authorization": f"Bearer {test_user.token}"}
    response = await client.get(
        "/api/v1/me",
        headers=headers
    )
    assert response.status_code == 200
    data = response.json()
    assert 'id' in data
    assert 'email' in data

async def test_token_refresh(client: AsyncClient, test_user):
    headers = {"Authorization": f"Bearer {test_user.token}"}
    response = await client.post(
        "/api/v1/auth/refresh",
        headers=headers
    )
    assert response.status_code == 200
    data = response.json()
    assert 'token' in data
