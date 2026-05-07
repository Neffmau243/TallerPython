# Taller API

Backend para la gestion operativa de un taller mecanico. El proyecto usa FastAPI,
SQLAlchemy 2.x, Pydantic v2 y MySQL, organizado por capas para separar API,
reglas de negocio, acceso a datos y entidades.

## Estado Actual

El backend ya cubre la cadena funcional principal:

```text
Login -> Cliente -> Vehiculo -> Servicio -> Pago -> Historial -> Dashboard
```

- El admin inicia sesion y recibe un JWT.
- Las rutas funcionales requieren sesion activa.
- Se registra un cliente y puede desactivarse sin borrar datos.
- Se asocia un vehiculo a un cliente.
- Se crea una orden de mantenimiento para ese vehiculo.
- La orden avanza de `pendiente` a `en proceso` y luego a `completado`.
- Los servicios completados aparecen automaticamente en historial.
- Los pagos se registran contra servicios y se pueden listar con filtros.
- El dashboard refleja conteos y resumenes desde la base de datos.

Para el contrato que debe respetar el equipo frontend, revisar:

```text
RutaFront.md
```

## Arquitectura

```text
app/
  config/        autenticacion, autorizacion, JWT, CORS y Swagger
  core/          conexion a DB, creacion de DB/tablas y chequeos
  models/        entidades SQLAlchemy
  schemas/       DTOs Pydantic
  mappers/       conversion DTO -> datos de modelo
  repositories/  consultas y persistencia
  services/      reglas de negocio
  routers/       controllers FastAPI
  scripts/       utilidades de DB, seed y diagnostico
  external/      integraciones externas futuras
tests/           pruebas de conexion, auth y flujo completo
main.py          entrypoint para uvicorn
```

La logica sensible de seguridad vive en `app/config` y `app/services`, no en
mappers. Por ejemplo, el hashing de contrasenas ocurre en `UsuarioService`.

## Requisitos

- Python 3.11+
- MySQL 8+ o compatible
- Usuario MySQL con permiso para crear base de datos y tablas

Instalacion:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Configuracion

Copia `.env.example` a `.env` y ajusta credenciales:

```env
APP_NAME=Taller API
APP_VERSION=0.1.0
DEBUG=true
API_PREFIX=/api/v1

MYSQL_DRIVER=asyncmy
MYSQL_HOST=127.0.0.1
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=1234
MYSQL_DATABASE=taller_db
MYSQL_ECHO=false

JWT_SECRET_KEY=change_this_secret
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

Si `DATABASE_URL` tiene valor, reemplaza los `MYSQL_*`.

## Base de Datos

Crear la base si no existe, generar tablas y aplicar upgrades seguros:

```bash
python -m app.scripts.init_db
```

Sembrar datos iniciales relacionados:

```bash
python -m app.scripts.seed_data
```

Verificar conexion y tablas:

```bash
python -m app.scripts.test_connection
```

Resumen rapido de datos:

```bash
python -m app.scripts.db_summary
```

## Ejecutar API

```bash
uvicorn main:app --reload
```

Swagger:

```text
http://127.0.0.1:8000/docs
```

Redoc:

```text
http://127.0.0.1:8000/redoc
```

## Autenticacion

Login JSON:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/auth/login-json ^
  -H "Content-Type: application/json" ^
  -d "{\"email\":\"admin@taller.com\",\"contrasena\":\"Admin12345\"}"
```

Swagger OAuth2:

- Endpoint: `/api/v1/auth/login`
- `username`: email del usuario
- `password`: contrasena

Rutas publicas:

- `GET /api/v1/health`
- `POST /api/v1/auth/login`
- `POST /api/v1/auth/login-json`

El resto requiere `Authorization: Bearer <token>`.

## Modulos y Endpoints

### Dashboard

Pantalla de inicio y resumen operativo.

- `GET /api/v1/dashboard/`

Devuelve:

- Total de clientes.
- Total de vehiculos.
- Servicios pendientes, en proceso y completados.
- Pagos del mes.
- Servicios recientes.

### Clientes

Gestiona clientes sin borrar historico.

- `GET /api/v1/clientes/`
- `GET /api/v1/clientes/?page=1&per_page=20`
- `GET /api/v1/clientes/?estado=activo&page=1&per_page=20`
- `POST /api/v1/clientes/`
- `PATCH /api/v1/clientes/{id_cliente}`
- `PATCH /api/v1/clientes/{id_cliente}/desactivar`
- `PATCH /api/v1/clientes/{id_cliente}/activar`
- `GET /api/v1/clientes/{id_cliente}/vehiculos?page=1&per_page=20`

### Vehiculos

Relaciona vehiculos con clientes.

- `GET /api/v1/vehiculos/`
- `GET /api/v1/vehiculos/?page=1&per_page=20`
- `GET /api/v1/vehiculos/?id_cliente=1&page=1&per_page=20`
- `POST /api/v1/vehiculos/`
- `PATCH /api/v1/vehiculos/{id_vehiculo}`

### Mantenimiento

Gestiona ordenes de servicio.

- `POST /api/v1/servicios/`
- `GET /api/v1/servicios/activos?page=1&per_page=20`
- `GET /api/v1/servicios/recientes?page=1&per_page=20`
- `PATCH /api/v1/servicios/{id_servicio}/estado`

Estados permitidos:

```text
pendiente -> en proceso -> completado
pendiente -> completado
```

Un servicio completado entra al historial automaticamente porque historial es una
consulta filtrada, no una tabla duplicada.

### Pagos

Registra y consulta pagos.

- `POST /api/v1/pagos/`
- `GET /api/v1/pagos/`
- `GET /api/v1/pagos/?page=1&per_page=20`
- `GET /api/v1/pagos/?id_metodo_pago=1&page=1&per_page=20`
- `GET /api/v1/pagos/?fecha_desde=2026-05-01T00:00:00&fecha_hasta=2026-05-31T23:59:59&page=1&per_page=20`
- `GET /api/v1/pagos/servicio/{id_servicio}`

## Paginacion

Los endpoints publicos de listado usan paginacion 1-based:

```text
page=1&per_page=20
```

- `page=1` es la primera pagina.
- `page=0` es invalido y devuelve `422`.
- `per_page` acepta de `1` a `500`.
- El frontend no debe enviar `offset`.

### Historial

Solo lectura. Muestra servicios completados con datos de cliente, vehiculo y total
pagado.

- `GET /api/v1/historial/`
- `GET /api/v1/historial/?id_cliente=1`
- `GET /api/v1/historial/?id_vehiculo=1`
- `GET /api/v1/historial/?fecha_desde=2026-05-01T00:00:00&fecha_hasta=2026-05-31T23:59:59`

## Datos Semilla

El seed crea:

- Metodos de pago: efectivo, tarjeta y transferencia.
- Usuarios: admin, recepcionista y mecanico.
- Clientes con vehiculos.
- Servicios pendientes, en proceso y completados.
- Pagos asociados a servicios, incluyendo pagos parciales.

Credencial de desarrollo:

```text
email: admin@taller.com
contrasena: Admin12345
```

## Pruebas

Ejecutar suite:

```bash
python -m pytest -q
```

La suite valida:

- Conexion a MySQL.
- Login y bloqueo de rutas sin sesion.
- Flujo completo:
  `Login -> Cliente -> Vehiculo -> Servicio -> Estado -> Historial -> Pago -> Dashboard`.

## Notas de Diseno

- `models/` define entidades SQLAlchemy y relaciones.
- `schemas/` define entrada/salida de API.
- `mappers/` solo convierte DTOs a datos de modelo.
- `services/` contiene reglas de negocio y seguridad de dominio.
- `repositories/` encapsula SQL y consultas.
- `historial` no es tabla: es una proyeccion de servicios completados.
- Los deletes funcionales se evitan; se prefiere desactivar para conservar historial.
