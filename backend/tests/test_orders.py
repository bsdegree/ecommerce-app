import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_cart_add_and_checkout(client: AsyncClient, admin_token: str, user_token: str):
    create_response = await client.post(
        "/api/products",
        json={"name": "Cart Product", "price": 50.00, "stock": 10},
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    product_id = create_response.json()["id"]

    add_response = await client.post(
        "/api/cart",
        json={"product_id": product_id, "quantity": 2},
        headers={"Authorization": f"Bearer {user_token}"},
    )
    assert add_response.status_code == 201

    cart_response = await client.get(
        "/api/cart",
        headers={"Authorization": f"Bearer {user_token}"},
    )
    assert cart_response.status_code == 200
    cart = cart_response.json()
    assert cart["total_items"] == 2
    assert cart["total_price"] == 100.00

    order_response = await client.post(
        "/api/orders",
        json={
            "shipping_address": "123 Test Street",
            "shipping_city": "Test City",
            "shipping_zip": "12345",
            "shipping_country": "US",
        },
        headers={"Authorization": f"Bearer {user_token}"},
    )
    assert order_response.status_code == 201
    order = order_response.json()
    assert order["total_amount"] == 100.00
    assert order["status"] == "pending"
    assert len(order["items"]) == 1

    empty_cart = await client.get(
        "/api/cart",
        headers={"Authorization": f"Bearer {user_token}"},
    )
    assert empty_cart.json()["total_items"] == 0


@pytest.mark.asyncio
async def test_list_orders(client: AsyncClient, user_token: str):
    response = await client.get(
        "/api/orders",
        headers={"Authorization": f"Bearer {user_token}"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "items" in data


@pytest.mark.asyncio
async def test_order_from_empty_cart(client: AsyncClient, user_token: str):
    response = await client.post(
        "/api/orders",
        json={
            "shipping_address": "123 Test Street",
            "shipping_city": "Test City",
            "shipping_zip": "12345",
            "shipping_country": "US",
        },
        headers={"Authorization": f"Bearer {user_token}"},
    )
    assert response.status_code == 400


@pytest.mark.asyncio
async def test_health_check(client: AsyncClient):
    response = await client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
