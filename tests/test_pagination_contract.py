from fastapi.testclient import TestClient

from app.main import app


def _auth_headers(client: TestClient) -> dict[str, str]:
    response = client.post(
        "/api/v1/auth/login-json",
        json={
            "email": "admin@taller.com",
            "contrasena": "Admin12345",
        },
    )
    assert response.status_code == 200
    return {"Authorization": f"Bearer {response.json()['access_token']}"}


def test_public_list_endpoints_use_one_based_pagination() -> None:
    with TestClient(app) as client:
        headers = _auth_headers(client)

        endpoints = [
            "/api/v1/clientes/",
            "/api/v1/vehiculos/",
            "/api/v1/pagos/",
            "/api/v1/servicios/recientes",
            "/api/v1/servicios/activos",
        ]

        for endpoint in endpoints:
            response = client.get(
                endpoint,
                params={"page": 1, "per_page": 1},
                headers=headers,
            )

            assert response.status_code == 200, endpoint
            assert isinstance(response.json(), list), endpoint


def test_public_list_endpoints_reject_page_zero() -> None:
    with TestClient(app) as client:
        headers = _auth_headers(client)

        endpoints = [
            "/api/v1/clientes/",
            "/api/v1/vehiculos/",
            "/api/v1/pagos/",
            "/api/v1/servicios/recientes",
            "/api/v1/servicios/activos",
        ]

        for endpoint in endpoints:
            response = client.get(
                endpoint,
                params={"page": 0, "per_page": 10},
                headers=headers,
            )

            assert response.status_code == 422, endpoint
