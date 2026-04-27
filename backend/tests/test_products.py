import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_category(client: AsyncClient, admin_token: str):
    response = await client.post(
        "/api/categories",
        json={"name": "Test Category", "description": "A test category"},
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Test Category"
    assert data["slug"] == "test-category"


@pytest.mark.asyncio
async def test_create_category_unauthorized(client: AsyncClient, user_token: str):
    response = await client.post(
        "/api/categories",
        json={"name": "Unauthorized Category"},
        headers={"Authorization": f"Bearer {user_token}"},
    )
    assert response.status_code == 403


@pytest.mark.asyncio
async def test_list_categories(client: AsyncClient, admin_token: str):
    await client.post(
        "/api/categories",
        json={"name": "Cat A"},
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    response = await client.get("/api/categories")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


@pytest.mark.asyncio
async def test_create_product(client: AsyncClient, admin_token: str):
    cat_response = await client.post(
        "/api/categories",
        json={"name": "Electronics Test"},
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    category_id = cat_response.json()["id"]

    response = await client.post(
        "/api/products",
        json={
            "name": "Test Product",
            "description": "A test product",
            "price": 29.99,
            "stock": 100,
            "category_id": category_id,
        },
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Test Product"
    assert data["price"] == 29.99


@pytest.mark.asyncio
async def test_list_products(client: AsyncClient, admin_token: str):
    await client.post(
        "/api/products",
        json={"name": "Prod List Test", "price": 10.00, "stock": 5},
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    response = await client.get("/api/products")
    assert response.status_code == 200
    data = response.json()
    assert "items" in data
    assert "total" in data


@pytest.mark.asyncio
async def test_get_product(client: AsyncClient, admin_token: str):
    create_response = await client.post(
        "/api/products",
        json={"name": "Get Product Test", "price": 15.00, "stock": 10},
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    product_id = create_response.json()["id"]

    response = await client.get(f"/api/products/{product_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Get Product Test"


@pytest.mark.asyncio
async def test_get_product_not_found(client: AsyncClient):
    response = await client.get("/api/products/99999")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_update_product(client: AsyncClient, admin_token: str):
    create_response = await client.post(
        "/api/products",
        json={"name": "Update Me", "price": 20.00, "stock": 5},
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    product_id = create_response.json()["id"]

    response = await client.put(
        f"/api/products/{product_id}",
        json={"price": 25.00},
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    assert response.status_code == 200
    assert response.json()["price"] == 25.00
