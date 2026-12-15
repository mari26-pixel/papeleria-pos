# Sistema de punto de venta para una papelería

Proyecto académico de base de datos para administrar clientes, proveedores, productos, inventario y ventas de una papelería.

## Tecnologías utilizadas

- Python 3.12
- PostgreSQL 16
- FastAPI
- psycopg2
- Docker y Docker Compose
- pgAdmin 4
- Git y GitHub

## Funcionalidades

- CRUD de clientes, proveedores y productos.
- Registro y consulta de ventas.
- Registro de detalles de venta.
- Validación de existencias.
- Descuento automático del inventario al vender.
- Consultas SQL para generar reportes.

## Base de datos

La base de datos se llama `papeleria` y contiene cinco tablas:

| Tabla | Descripción |
|---|---|
| clientes | Información de los clientes. |
| proveedores | Información de los proveedores. |
| productos | Productos, precios, existencias y proveedor. |
| ventas | Registro de las ventas realizadas. |
| detalle_venta | Productos y cantidades de cada venta. |

### Relaciones

- clientes 1:N ventas.
- proveedores 1:N productos.
- ventas 1:N detalle_venta.
- productos 1:N detalle_venta.

El diagrama entidad-relación está en `tablas e_r.png`.

## Estructura del proyecto

- `clientes.py`: operaciones CRUD de clientes.
- `proveedores.py`: operaciones CRUD de proveedores.
- `productos.py`: operaciones CRUD de productos.
- `ventas.py`: registro y consulta de ventas.
- `conexion.py`: conexión con PostgreSQL.
- `main.py`: API desarrollada con FastAPI.
- `menu.py`: menú de operaciones por terminal.
- `init.sql`: creación de las tablas.
- `Dockerfile`: configuración de la imagen de la API.
- `docker-compose.yml`: configuración de los contenedores.
- `requirements.txt`: dependencias de Python.

## Requisitos

- Docker.
- Docker Compose.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/mari26-pixel/papeleria-pos.git
cd papeleria-pos
## Detener los contenedores

Para detener los servicios sin eliminar los datos:

docker compose down

Para iniciarlos nuevamente:

docker compose up -d

## Autoría

Proyecto académico desarrollado para la asignatura de Bases de Datos.

Repositorio: https://github.com/mari26-pixel/papeleria-pos