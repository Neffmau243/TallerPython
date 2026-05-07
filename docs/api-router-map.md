# Taller API - Router Map

Fuente revisada:

- `app/main.py`: registra `api_router` con prefijo global `settings.API_PREFIX`.
- `app/config/settings.py`: `API_PREFIX` por defecto es `/api/v1`.
- `app/routers/api.py`: incluye `health`, `auth`, `dashboard`, `clientes`, `vehiculos`, `servicios`, `pagos` e `historial`.
- `app.main:app.openapi()`: usado para confirmar metodos, paths, parametros, bodies y seguridad.

Base local sugerida:

```text
http://127.0.0.1:8000
```

## Auth

La API usa Bearer JWT. Primero ejecuta `POST /api/v1/auth/login-json` o `POST /api/v1/auth/login`. La collection de Postman guarda el token en `{{accessToken}}` automaticamente al hacer login correcto.

Credenciales del seed segun `README.md`:

```json
{
  "email": "admin@taller.com",
  "contrasena": "Admin12345"
}
```

## Roles por router

| Router | Seguridad | Roles permitidos |
| --- | --- | --- |
| `health` | Publico | No aplica |
| `auth/login` | Publico | No aplica |
| `auth/login-json` | Publico | No aplica |
| `auth/me` | Bearer JWT | Usuario activo |
| `dashboard` | Bearer JWT | Usuario activo |
| `clientes` | Bearer JWT | `admin`, `recepcionista` |
| `vehiculos` | Bearer JWT | `admin`, `recepcionista` |
| `servicios` | Bearer JWT | `admin`, `recepcionista`, `mecanico` |
| `pagos` | Bearer JWT | `admin`, `recepcionista` |
| `historial` | Bearer JWT | Usuario activo |

## Endpoints

| Metodo | Path completo | Auth | Body / parametros |
| --- | --- | --- | --- |
| `GET` | `/api/v1/health` | No | Sin body |
| `POST` | `/api/v1/auth/login` | No | Form URL encoded: `username`, `password`; opcionales: `grant_type`, `scope`, `client_id`, `client_secret` |
| `POST` | `/api/v1/auth/login-json` | No | JSON `LoginRequest`: `email`, `contrasena` |
| `GET` | `/api/v1/auth/me` | Si | Sin body |
| `GET` | `/api/v1/dashboard/` | Si | Sin body |
| `POST` | `/api/v1/clientes/` | Si | JSON `ClienteCreate` |
| `GET` | `/api/v1/clientes/` | Si | Query opcional: `estado` (`activo`, `inactivo`); paginacion: `page` default `1`, `per_page` default `100` min `1` max `500` |
| `GET` | `/api/v1/clientes/{id_cliente}/vehiculos` | Si | Path: `id_cliente`; paginacion: `page`, `per_page` |
| `PATCH` | `/api/v1/clientes/{id_cliente}` | Si | Path: `id_cliente`; JSON `ClienteUpdate` |
| `PATCH` | `/api/v1/clientes/{id_cliente}/desactivar` | Si | Path: `id_cliente`; sin body |
| `PATCH` | `/api/v1/clientes/{id_cliente}/activar` | Si | Path: `id_cliente`; sin body |
| `POST` | `/api/v1/vehiculos/` | Si | JSON `VehiculoCreate` |
| `GET` | `/api/v1/vehiculos/` | Si | Query opcional: `id_cliente`; paginacion: `page`, `per_page` |
| `PATCH` | `/api/v1/vehiculos/{id_vehiculo}` | Si | Path: `id_vehiculo`; JSON `VehiculoUpdate` |
| `POST` | `/api/v1/servicios/` | Si | JSON `OrdenMantenimientoCreate` |
| `GET` | `/api/v1/servicios/recientes` | Si | Paginacion: `page`, `per_page` |
| `GET` | `/api/v1/servicios/activos` | Si | Paginacion: `page`, `per_page` |
| `PATCH` | `/api/v1/servicios/{id_servicio}/estado` | Si | Path: `id_servicio`; JSON `ServicioEstadoUpdate` |
| `POST` | `/api/v1/pagos/` | Si | JSON `PagoCreate` |
| `GET` | `/api/v1/pagos/` | Si | Query opcionales: `fecha_desde`, `fecha_hasta`, `id_metodo_pago`; paginacion: `page`, `per_page` |
| `GET` | `/api/v1/pagos/servicio/{id_servicio}` | Si | Path: `id_servicio` |
| `GET` | `/api/v1/historial/` | Si | Query opcionales: `id_cliente`, `id_vehiculo`, `fecha_desde`, `fecha_hasta` |

## Bodies de prueba

### `POST /api/v1/auth/login-json`

```json
{
  "email": "admin@taller.com",
  "contrasena": "Admin12345"
}
```

### `POST /api/v1/clientes/`

```json
{
  "nombre_completo": "Juan Perez",
  "telefono": "999888777",
  "email": "juan.perez@example.com"
}
```

### `PATCH /api/v1/clientes/{id_cliente}`

```json
{
  "nombre_completo": "Juan Perez Actualizado",
  "telefono": "999888000",
  "email": "juan.actualizado@example.com",
  "estado": "activo"
}
```

Valores permitidos para `estado` de cliente: `activo`, `inactivo`.

### `POST /api/v1/vehiculos/`

```json
{
  "placa": "ABC123",
  "marca": "Toyota",
  "modelo": "Corolla",
  "anio": 2020,
  "color": "Blanco",
  "id_cliente": 1
}
```

### `PATCH /api/v1/vehiculos/{id_vehiculo}`

```json
{
  "placa": "ABC123",
  "marca": "Toyota",
  "modelo": "Corolla XEI",
  "anio": 2020,
  "color": "Gris",
  "id_cliente": 1
}
```

### `POST /api/v1/servicios/`

```json
{
  "id_vehiculo": 1,
  "descripcion_trabajo": "Cambio de aceite y revision general",
  "fecha_estimada_entrega": "2026-05-10T18:00:00"
}
```

### `PATCH /api/v1/servicios/{id_servicio}/estado`

Valores permitidos para `estado`: `pendiente`, `en proceso`, `completado`.

```json
{
  "estado": "en proceso"
}
```

### `POST /api/v1/pagos/`

```json
{
  "id_servicio": 1,
  "monto": "120.50",
  "id_metodo_pago": 1,
  "notas": "Pago parcial"
}
```

## Collection Postman

Archivo generado:

```text
postman/Taller_API.postman_collection.json
```

Variables incluidas:

| Variable | Valor inicial |
| --- | --- |
| `baseUrl` | `http://127.0.0.1:8000` |
| `apiPrefix` | `/api/v1` |
| `email` | `admin@taller.com` |
| `contrasena` | `Admin12345` |
| `estado_cliente` | `activo` |
| `accessToken` | Vacio; se llena con login |
| `id_cliente` | `1` |
| `id_vehiculo` | `1` |
| `id_servicio` | `1` |
| `id_metodo_pago` | `1` |
| `page` | `1` |
| `per_page` | `100` |
| `fecha_desde` | `2026-04-01T00:00:00` |
| `fecha_hasta` | `2026-05-31T23:59:59` |

Nota para `/api/v1/historial/`: este endpoint solo devuelve servicios con `estado = "completado"`. Si consultas con `id_cliente`, `id_vehiculo` y fechas, los tres filtros deben coincidir con un servicio completado. En el seed, `id_cliente=1` + `id_vehiculo=1` tiene historial en abril de 2026, por eso `fecha_desde` queda en `2026-04-01T00:00:00`.
