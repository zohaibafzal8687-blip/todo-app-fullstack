import pytest
from httpx import AsyncClient
from backend.tests.conftest import app, client, test_user

async def test_create_todo(client: AsyncClient, test_user):
    headers = {"Authorization": f"Bearer {test_user.token}"}
    response = await client.post(
        "/api/v1/todos",
        json={"title": "Test Todo", "description": "This is a test todo."},
        headers=headers
    )
    assert response.status_code == 200
    data = response.json()
    assert 'id' in data
    assert 'user_id' in data
    assert 'title' in data
    assert 'description' in data
    assert 'is_completed' in data
    assert 'created_at' in data
    assert 'updated_at' in data

async def test_get_todos(client: AsyncClient, test_user):
    headers = {"Authorization": f"Bearer {test_user.token}"}
    response = await client.get(
        "/api/v1/todos",
        headers=headers
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

async def test_get_todo(client: AsyncClient, test_user):
    headers = {"Authorization": f"Bearer {test_user.token}"}
    response = await client.post(
        "/api/v1/todos",
        json={"title": "Test Todo", "description": "This is a test todo."},
        headers=headers
    )
    assert response.status_code == 200
    data = response.json()
    todo_id = data['id']
    response = await client.get(
        f"/api/v1/todos/{todo_id}",
        headers=headers
    )
    assert response.status_code == 200
    data = response.json()
    assert 'id' in data
    assert 'user_id' in data
    assert 'title' in data
    assert 'description' in data
    assert 'is_completed' in data
    assert 'created_at' in data
    assert 'updated_at' in data

async def test_update_todo(client: AsyncClient, test_user):
    headers = {"Authorization": f"Bearer {test_user.token}"}
    response = await client.post(
        "/api/v1/todos",
        json={"title": "Test Todo", "description": "This is a test todo."},
        headers=headers
    )
    assert response.status_code == 200
    data = response.json()
    todo_id = data['id']
    response = await client.put(
        f"/api/v1/todos/{todo_id}",
        json={"title": "Updated Todo", "is_completed": True},
        headers=headers
    )
    assert response.status_code == 200
    data = response.json()
    assert 'id' in data
    assert 'user_id' in data
    assert 'title' == "Updated Todo"
    assert 'description' in data
    assert 'is_completed' is True
    assert 'created_at' in data
    assert 'updated_at' in data

async def test_delete_todo(client: AsyncClient, test_user):
    headers = {"Authorization": f"Bearer {test_user.token}"}
    response = await client.post(
        "/api/v1/todos",
        json={"title": "Test Todo", "description": "This is a test todo."},
        headers=headers
    )
    assert response.status_code == 200
    data = response.json()
    todo_id = data['id']
    response = await client.delete(
        f"/api/v1/todos/{todo_id}",
        headers=headers
    )
    assert response.status_code == 200
    data = response.json()
    assert 'message' in data
