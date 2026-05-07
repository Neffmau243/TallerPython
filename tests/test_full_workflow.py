from datetime import datetime, timedelta
from uuid import uuid4

from fastapi.testclient import TestClient

from app.main import app


def test_full_workflow_from_login_to_dashboard() -> None:
    suffix = uuid4().hex[:8]

    with TestClient(app) as client:
        login_response = client.post(
            "/api/v1/auth/login-json",
            json={
                "email": "admin@taller.com",
                "contrasena": "Admin12345",
            },
        )
        assert login_response.status_code == 200
        headers = {"Authorization": f"Bearer {login_response.json()['access_token']}"}

        cliente_response = client.post(
            "/api/v1/clientes/",
            json={
                "nombre_completo": f"Cliente Flujo {suffix}",
                "telefono": "999111222",
                "email": f"flujo.{suffix}@example.com",
            },
            headers=headers,
        )
        assert cliente_response.status_code == 201
        cliente = cliente_response.json()
        assert cliente["estado"] == "activo"

        vehiculo_response = client.post(
            "/api/v1/vehiculos/",
            json={
                "placa": f"FW{suffix[:4]}",
                "marca": "Toyota",
                "modelo": "Yaris",
                "anio": 2021,
                "color": "Rojo",
                "id_cliente": cliente["id_cliente"],
            },
            headers=headers,
        )
        assert vehiculo_response.status_code == 201
        vehiculo = vehiculo_response.json()

        servicio_response = client.post(
            "/api/v1/servicios/",
            json={
                "id_vehiculo": vehiculo["id_vehiculo"],
                "descripcion_trabajo": f"Revision integral flujo {suffix}",
                "fecha_estimada_entrega": (datetime.now() + timedelta(days=2)).isoformat(),
            },
            headers=headers,
        )
        assert servicio_response.status_code == 201
        servicio = servicio_response.json()
        assert servicio["estado"] == "pendiente"

        activos_response = client.get("/api/v1/servicios/activos", headers=headers)
        assert activos_response.status_code == 200
        assert servicio["id_servicio"] in {
            item["id_servicio"] for item in activos_response.json()
        }

        en_proceso_response = client.patch(
            f"/api/v1/servicios/{servicio['id_servicio']}/estado",
            json={"estado": "en proceso"},
            headers=headers,
        )
        assert en_proceso_response.status_code == 200
        assert en_proceso_response.json()["estado"] == "en proceso"

        completado_response = client.patch(
            f"/api/v1/servicios/{servicio['id_servicio']}/estado",
            json={"estado": "completado"},
            headers=headers,
        )
        assert completado_response.status_code == 200
        assert completado_response.json()["estado"] == "completado"

        historial_response = client.get(
            f"/api/v1/historial/?id_vehiculo={vehiculo['id_vehiculo']}",
            headers=headers,
        )
        assert historial_response.status_code == 200
        assert servicio["id_servicio"] in {
            item["id_servicio"] for item in historial_response.json()
        }

        pago_response = client.post(
            "/api/v1/pagos/",
            json={
                "id_servicio": servicio["id_servicio"],
                "monto": "321.50",
                "id_metodo_pago": 1,
                "notas": "Pago del flujo automatizado.",
            },
            headers=headers,
        )
        assert pago_response.status_code == 201

        pagos_response = client.get(
            "/api/v1/pagos/?id_metodo_pago=1",
            headers=headers,
        )
        assert pagos_response.status_code == 200
        assert pago_response.json()["id_pago"] in {
            item["id_pago"] for item in pagos_response.json()
        }

        dashboard_response = client.get("/api/v1/dashboard/", headers=headers)
        assert dashboard_response.status_code == 200
        dashboard = dashboard_response.json()
        assert dashboard["total_clientes"] >= 1
        assert dashboard["total_vehiculos"] >= 1
        assert dashboard["servicios_completados"] >= 1
