# RutaFront - Contrato Frontend

Este documento define los contratos que el frontend debe respetar para consumir el
backend del Taller API sin inconsistencias de rutas, nombres o paginacion.

## Regla Principal

No inventar nombres de rutas, modulos, estados ni campos. Todo consumo debe salir
de constantes compartidas en el frontend.

Ejemplo recomendado:

```ts
export const FRONT_ROUTES = {
  login: "/login",
  dashboard: "/dashboard",
  clientes: "/clientes",
  vehiculos: "/vehiculos",
  mantenimiento: "/mantenimiento",
  pagos: "/pagos",
  historial: "/historial",
} as const;

export const API_ROUTES = {
  authLogin: "/api/v1/auth/login-json",
  authMe: "/api/v1/auth/me",
  dashboard: "/api/v1/dashboard/",
  clientes: "/api/v1/clientes/",
  vehiculos: "/api/v1/vehiculos/",
  servicios: "/api/v1/servicios/",
  serviciosActivos: "/api/v1/servicios/activos",
  serviciosRecientes: "/api/v1/servicios/recientes",
  pagos: "/api/v1/pagos/",
  historial: "/api/v1/historial/",
} as const;
```

Evitar nombres libres como `paginaLogin`, `paginla_login`, `viewLogin`,
`pantalla_login`. Si el modulo es login, el nombre canonico es `login`.

## Convenciones de Nombre

### Rutas Frontend

Usar kebab-case en URL cuando haya mas de una palabra:

```text
/login
/dashboard
/clientes
/vehiculos
/mantenimiento
/pagos
/historial
```

### Componentes

Usar PascalCase:

```text
LoginPage
DashboardPage
ClientesPage
VehiculosPage
MantenimientoPage
PagosPage
HistorialPage
```

### Archivos

Usar kebab-case:

```text
login-page.tsx
dashboard-page.tsx
clientes-page.tsx
vehiculos-page.tsx
mantenimiento-page.tsx
pagos-page.tsx
historial-page.tsx
```

### Variables y funciones

Usar camelCase:

```ts
const currentPage = 1;
const selectedClienteId = 10;
const fetchClientes = async () => {};
```

### Campos de API

El backend usa snake_case. El frontend debe enviar y leer exactamente esos nombres:

```json
{
  "nombre_completo": "Ana Torres",
  "id_cliente": 1,
  "id_vehiculo": 3,
  "fecha_estimada_entrega": "2026-05-10T10:00:00"
}
```

No enviar variantes como `nombreCompleto`, `clienteId`, `idCliente` o
`fechaEstimadaEntrega` directamente al backend, salvo que exista un mapper
frontend explicito y probado.

## Autenticacion

### Login

Endpoint:

```http
POST /api/v1/auth/login-json
```

Request:

```json
{
  "email": "admin@taller.com",
  "contrasena": "Admin12345"
}
```

Response:

```json
{
  "access_token": "jwt",
  "token_type": "bearer",
  "user": {
    "id_usuario": 1,
    "nombre": "Admin Taller",
    "email": "admin@taller.com",
    "rol": "admin",
    "estado": "activo"
  }
}
```

### Sesion

Todas las rutas funcionales deben enviar:

```http
Authorization: Bearer <access_token>
```

Si una ruta responde `401`, el frontend debe enviar al usuario a `/login`.

Si una ruta responde `403`, el usuario tiene sesion pero no permiso para esa accion.

## Paginacion

La paginacion publica del backend es **1-based**.

Contrato:

```text
page empieza en 1
per_page define cuantos elementos vienen por pagina
```

Ejemplo:

```http
GET /api/v1/clientes/?page=1&per_page=20
```

Reglas:

- `page=1` es la primera pagina.
- `page=0` es invalido y devuelve `422`.
- `per_page` minimo: `1`.
- `per_page` maximo: `500`.
- No usar `offset` desde el frontend.
- No usar `limit` desde el frontend para endpoints paginados.

Endpoints paginados:

```text
GET /api/v1/clientes/?page=1&per_page=20
GET /api/v1/vehiculos/?page=1&per_page=20
GET /api/v1/pagos/?page=1&per_page=20
GET /api/v1/servicios/recientes?page=1&per_page=20
GET /api/v1/servicios/activos?page=1&per_page=20
```

## Estados Permitidos

### Cliente

```text
activo
inactivo
```

### Usuario

```text
activo
inactivo
```

### Servicio

```text
pendiente
en proceso
completado
```

Transiciones validas:

```text
pendiente -> en proceso
pendiente -> completado
en proceso -> completado
```

No crear estados visuales con nombres distintos como `finalizado`, `terminado`,
`proceso`, `enProceso` o `in_progress` para comunicarse con la API.

## Modulos Frontend

### Login

Ruta frontend:

```text
/login
```

Backend:

```text
POST /api/v1/auth/login-json
GET /api/v1/auth/me
```

Responsabilidades:

- Enviar email y contrasena.
- Guardar token.
- Redirigir a `/dashboard` si login es correcto.
- Redirigir a `/login` si no hay sesion.

### Dashboard

Ruta frontend:

```text
/dashboard
```

Backend:

```text
GET /api/v1/dashboard/
```

Campos principales:

```text
total_clientes
total_vehiculos
servicios_pendientes
servicios_en_proceso
servicios_completados
pagos_mes
servicios_recientes
```

### Clientes

Ruta frontend:

```text
/clientes
```

Backend:

```text
GET /api/v1/clientes/?page=1&per_page=20
GET /api/v1/clientes/?estado=activo&page=1&per_page=20
POST /api/v1/clientes/
PATCH /api/v1/clientes/{id_cliente}
PATCH /api/v1/clientes/{id_cliente}/desactivar
PATCH /api/v1/clientes/{id_cliente}/activar
GET /api/v1/clientes/{id_cliente}/vehiculos?page=1&per_page=20
```

Crear cliente:

```json
{
  "nombre_completo": "Ana Torres",
  "telefono": "987654321",
  "email": "ana.torres@example.com"
}
```

### Vehiculos

Ruta frontend:

```text
/vehiculos
```

Backend:

```text
GET /api/v1/vehiculos/?page=1&per_page=20
GET /api/v1/vehiculos/?id_cliente=1&page=1&per_page=20
POST /api/v1/vehiculos/
PATCH /api/v1/vehiculos/{id_vehiculo}
```

Crear vehiculo:

```json
{
  "placa": "ABC-123",
  "marca": "Toyota",
  "modelo": "Corolla",
  "anio": 2018,
  "color": "Plata",
  "id_cliente": 1
}
```

### Mantenimiento

Ruta frontend:

```text
/mantenimiento
```

Backend:

```text
GET /api/v1/servicios/activos?page=1&per_page=20
GET /api/v1/servicios/recientes?page=1&per_page=20
POST /api/v1/servicios/
PATCH /api/v1/servicios/{id_servicio}/estado
```

Crear orden:

```json
{
  "id_vehiculo": 1,
  "descripcion_trabajo": "Cambio de aceite y filtro",
  "fecha_estimada_entrega": "2026-05-10T10:00:00"
}
```

Actualizar estado:

```json
{
  "estado": "en proceso"
}
```

### Pagos

Ruta frontend:

```text
/pagos
```

Backend:

```text
GET /api/v1/pagos/?page=1&per_page=20
GET /api/v1/pagos/?id_metodo_pago=1&page=1&per_page=20
GET /api/v1/pagos/?fecha_desde=2026-05-01T00:00:00&fecha_hasta=2026-05-31T23:59:59&page=1&per_page=20
GET /api/v1/pagos/servicio/{id_servicio}
POST /api/v1/pagos/
```

Crear pago:

```json
{
  "id_servicio": 1,
  "monto": "180.00",
  "id_metodo_pago": 1,
  "notas": "Pago total del servicio."
}
```

### Historial

Ruta frontend:

```text
/historial
```

Backend:

```text
GET /api/v1/historial/
GET /api/v1/historial/?id_cliente=1
GET /api/v1/historial/?id_vehiculo=1
GET /api/v1/historial/?fecha_desde=2026-05-01T00:00:00&fecha_hasta=2026-05-31T23:59:59
```

Reglas:

- Solo lectura.
- No crear pantalla de edicion de historial.
- Si se necesita corregir algo, editar la orden/pago original, no el historial.

## Manejo de Errores

Respuestas esperadas:

```text
200 OK
201 Created
400 Regla de negocio invalida
401 Sin sesion o token invalido
403 Sin permisos
404 Recurso no encontrado
409 Conflicto de datos
422 Payload o query params invalidos
```

El frontend debe mostrar mensajes de error desde `detail` cuando exista.

## Checklist Para Nuevas Pantallas

Antes de crear una pantalla o hook:

- Verificar que la ruta exista en `FRONT_ROUTES`.
- Verificar que el endpoint exista en `API_ROUTES`.
- Usar `page` y `per_page`, nunca `offset`.
- Mantener snake_case al hablar con la API.
- No duplicar strings de estados.
- No inventar nombres de modulos.
- Probar flujo sin token y con token expirado.
- Probar respuesta `422` para formularios invalidos.
