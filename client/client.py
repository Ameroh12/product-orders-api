from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import requests


@dataclass
class APIError(Exception):
    status_code: int
    detail: Any

    def __str__(self) -> str:
        return f"APIError(status_code={self.status_code}, detail={self.detail})"


class APIClient:
    def __init__(self, base_url: str) -> None:
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()

    def _request(self, method: str, path: str, *, expect_json: bool = True, **kwargs: Any) -> Any:
        response = self.session.request(method, f"{self.base_url}{path}", **kwargs)
        if response.status_code >= 400:
            raise APIError(response.status_code, response.text)
        return response.json() if expect_json else response

    def register(self, full_name: str, email: str, password: str) -> Any:
        return self._request(
            "post",
            "/auth/register",
            json={"full_name": full_name, "email": email, "password": password},
        )

    def login(self, email: str, password: str) -> str:
        response = self._request(
            "post",
            "/auth/login",
            data={"username": email, "password": password},
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )
        token = response["access_token"]
        self.session.headers.update({"Authorization": f"Bearer {token}"})
        return token

    def list_products(self) -> Any:
        return self._request("get", "/products/")

    def create_product(self, name: str, price: float, stock: int, description: str | None = None) -> Any:
        payload = {"name": name, "price": price, "stock": stock, "description": description}
        return self._request("post", "/products/", json=payload)

    def update_product(self, product_id: int, **updates: Any) -> Any:
        return self._request("put", f"/products/{product_id}", json=updates)

    def delete_product(self, product_id: int) -> None:
        self._request("delete", f"/products/{product_id}", expect_json=False)

    def create_order(self, items: list[dict[str, int]]) -> Any:
        return self._request("post", "/orders/", json={"items": items})

    def list_orders(self) -> Any:
        return self._request("get", "/orders/")

    def current_user(self) -> Any:
        return self._request("get", "/users/me")


def demo() -> None:
    client = APIClient("http://localhost:8000")
    email = "demo@example.com"
    password = "DemoPass123"
    try:
        client.register("Demo User", email, password)
    except APIError as exc:
        if exc.status_code != 400:
            raise
    client.login(email, password)
    product = client.create_product("Sample", 9.99, 5, "Sample product")
    order = client.create_order([{"product_id": product["id"], "quantity": 1}])
    print("Created order:", order)


if __name__ == "__main__":  # pragma: no cover - convenience entry point
    demo()
