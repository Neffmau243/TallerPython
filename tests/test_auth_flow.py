from fastapi.testclient import TestClient

from app.main import app


def test_login_returns_token_and_unlocks_dashboard() -> None:
    with TestClient(app) as client:
        login_response = client.post(
            "/api/v1/auth/login-json",
            json={
                "email": "admin@taller.com",
                "contrasena": "Admin12345",
            },
        )

        assert login_response.status_code == 200
        token = login_response.json()["access_token"]

        dashboard_response = client.get(
            "/api/v1/dashboard/",
            headers={"Authorization": f"Bearer {token}"},
        )

        assert dashboard_response.status_code == 200
        assert dashboard_response.json()["total_clientes"] >= 1


def test_dashboard_requires_active_session() -> None:
    with TestClient(app) as client:
        response = client.get("/api/v1/dashboard/")

    assert response.status_code == 401
