from fastapi.testclient import TestClient


def register_user(client: TestClient, email: str, password: str) -> None:
    response = client.post(
        "/auth/register",
        json={"full_name": "Test User", "email": email, "password": password},
    )
    assert response.status_code == 201, response.text


def login_user(client: TestClient, email: str, password: str) -> str:
    response = client.post(
        "/auth/login",
        data={"username": email, "password": password},
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    assert response.status_code == 200, response.text
    return response.json()["access_token"]


def test_full_api_flow(client: TestClient):
    email = "user@example.com"
    password = "ComplexPwd123"

    register_user(client, email, password)
    token = login_user(client, email, password)
    auth_headers = {"Authorization": f"Bearer {token}"}

    product_payload = {
        "name": "Laptop",
        "description": "High-end workstation",
        "price": 2499.99,
        "stock": 10,
    }
    create_response = client.post("/products/", json=product_payload, headers=auth_headers)
    assert create_response.status_code == 201, create_response.text
    product_id = create_response.json()["id"]

    list_response = client.get("/products/", headers=auth_headers)
    assert list_response.status_code == 200
    products = list_response.json()
    assert any(p["id"] == product_id for p in products)

    update_response = client.put(
        f"/products/{product_id}",
        json={"stock": 5},
        headers=auth_headers,
    )
    assert update_response.status_code == 200
    assert update_response.json()["stock"] == 5

    order_payload = {"items": [{"product_id": product_id, "quantity": 2}]}
    order_response = client.post("/orders/", json=order_payload, headers=auth_headers)
    assert order_response.status_code == 201, order_response.text
    order_data = order_response.json()
    assert order_data["total_amount"] == 2 * product_payload["price"]

    orders_response = client.get("/orders/", headers=auth_headers)
    assert orders_response.status_code == 200
    orders = orders_response.json()
    assert len(orders) == 1

    me_response = client.get("/users/me", headers=auth_headers)
    assert me_response.status_code == 200
    assert me_response.json()["email"] == email
