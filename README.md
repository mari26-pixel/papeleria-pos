# Sistema de punto de venta para una papelería

## 1. Descripción del proyecto

Este proyecto consiste en el desarrollo de un sistema de punto de venta (POS) para una papelería. Su objetivo es administrar los clientes, proveedores, productos, inventario y ventas mediante una base de datos relacional.

El sistema permite registrar y consultar información, administrar productos y controlar las existencias automáticamente al realizar una venta.

## 2. Tecnologías utilizadas

- Python 3.12
- PostgreSQL 16
- FastAPI
- psycopg2
- Docker y Docker Compose
- pgAdmin 4
- Git y GitHub

## 3. Funcionalidades

- Registrar, consultar, modificar y eliminar clientes.
- Registrar, consultar, modificar y eliminar proveedores.
- Registrar, consultar, modificar y eliminar productos.
- Registrar y consultar ventas.
- Registrar los detalles de cada venta.
- Validar que existan suficientes productos en inventario.
- Descontar automáticamente las existencias al realizar una venta.
- Generar reportes mediante consultas SQL.

## 4. Diseño de la base de datos

La base de datos se llama `papeleria` y está formada por cinco tablas:

| Tabla | Descripción |
|---|---|
| clientes | Almacena la información de los clientes. |
| proveedores | Almacena la información de los proveedores. |
| productos | Guarda los productos, precios, existencias y proveedor. |
| ventas | Registra las ventas realizadas y el cliente correspondiente. |
| detalle_venta | Almacena los productos, cantidades y subtotales de cada venta. |

### Relaciones entre las tablas

- Clientes 1:N Ventas.
- Proveedores 1:N Productos.
- Ventas 1:N Detalle_venta.
- Productos 1:N Detalle_venta.

Las tablas utilizan claves primarias para identificar sus registros y claves foráneas para establecer las relaciones entre ellas.

### Diagrama entidad-relación

El siguiente archivo contiene el modelo E-R de la base de datos:

![Diagrama entidad-relación](tablas%20e_r.png)

## 5. Estructura del proyecto

- `clientes.py`: operaciones CRUD de clientes.
- `proveedores.py`: operaciones CRUD de proveedores.
- `productos.py`: operaciones CRUD de productos.
- `ventas.py`: registro y consulta de ventas.
- `conexion.py`: configuración de la conexión con PostgreSQL.
- `main.py`: API desarrollada con FastAPI.
- `menu.py`: menú de operaciones por terminal.
- `init.sql`: creación de las tablas de la base de datos.
- `Dockerfile`: configuración de la imagen de la API.
- `docker-compose.yml`: configuración de los contenedores.
- `requirements.txt`: dependencias de Python.

## 6. Consultas SQL

A continuación se describen las diez consultas principales utilizadas en el proyecto.

### Consulta 1. Mostrar todos los productos

Permite consultar todos los productos registrados en la papelería, incluyendo su precio y existencias.

```sql
SELECT * FROM productos;
```

### Consulta 2. Productos con poco inventario

Muestra los productos que tienen menos de 15 unidades disponibles, lo que permite identificar cuándo es necesario reabastecer el inventario.

```sql
SELECT *
FROM productos
WHERE stock < 15;
```

### Consulta 3. Productos con sus proveedores

Utiliza INNER JOIN para mostrar cada producto junto con la información de su proveedor.

```sql
SELECT p.nombre AS producto,
       p.precio,
       p.stock,
       pr.nombre AS proveedor
FROM productos p
INNER JOIN proveedores pr
ON p.id_proveedor = pr.id_proveedor;
```

### Consulta 4. Ventas con información de clientes

Muestra las ventas realizadas junto con el nombre del cliente correspondiente.

```sql
SELECT v.id_venta,
       v.fecha,
       v.total,
       c.nombre AS cliente
FROM ventas v
INNER JOIN clientes c
ON v.id_cliente = c.id_cliente;
```

### Consulta 5. Detalles de las ventas

Permite consultar los productos que forman parte de cada venta, mostrando el cliente, el producto, la cantidad y el subtotal.

```sql
SELECT v.id_venta,
       c.nombre AS cliente,
       p.nombre AS producto,
       dv.cantidad,
       dv.subtotal
FROM detalle_venta dv
INNER JOIN ventas v
ON dv.id_venta = v.id_venta
INNER JOIN productos p
ON dv.id_producto = p.id_producto
INNER JOIN clientes c
ON v.id_cliente = c.id_cliente;
```

### Consulta 6. Total de ventas

Calcula el importe acumulado de todas las ventas registradas.

```sql
SELECT SUM(total) AS total_ventas
FROM ventas;
```

### Consulta 7. Total comprado por cada cliente

Agrupa las ventas por cliente y calcula cuánto dinero ha gastado cada uno.

```sql
SELECT c.nombre,
       SUM(v.total) AS total_comprado
FROM clientes c
INNER JOIN ventas v
ON c.id_cliente = v.id_cliente
GROUP BY c.id_cliente, c.nombre;
```

### Consulta 8. Productos más vendidos

Muestra los productos ordenados de mayor a menor según la cantidad total de unidades vendidas.

```sql
SELECT p.nombre,
       SUM(dv.cantidad) AS unidades_vendidas
FROM productos p
INNER JOIN detalle_venta dv
ON p.id_producto = dv.id_producto
GROUP BY p.id_producto, p.nombre
ORDER BY unidades_vendidas DESC;
```

### Consulta 9. Cantidad de productos por proveedor

Cuenta cuántos productos tiene registrados cada proveedor. Se utiliza LEFT JOIN para incluir también a los proveedores que todavía no tienen productos asociados.

```sql
SELECT pr.nombre AS proveedor,
       COUNT(p.id_producto) AS cantidad_productos
FROM proveedores pr
LEFT JOIN productos p
ON pr.id_proveedor = p.id_proveedor
GROUP BY pr.id_proveedor, pr.nombre;
```

### Consulta 10. Clientes sin compras

Identifica a los clientes que todavía no tienen ninguna venta registrada.

```sql
SELECT c.*
FROM clientes c
LEFT JOIN ventas v
ON c.id_cliente = v.id_cliente
WHERE v.id_venta IS NULL;
```

## 7. Operaciones CRUD

El sistema implementa las operaciones CRUD:

- **CREATE:** registrar nuevos clientes, proveedores y productos.
- **READ:** consultar los registros almacenados.
- **UPDATE:** modificar información de clientes, proveedores y productos.
- **DELETE:** eliminar clientes, proveedores y productos, respetando las relaciones de la base de datos.

En el módulo de ventas se implementa el registro y la consulta de ventas, así como el registro de sus detalles y la actualización automática del inventario.

## 8. API

La API fue desarrollada utilizando FastAPI y permite interactuar con las operaciones del sistema.

Para consultar y probar los endpoints se puede acceder a la documentación interactiva de Swagger:

`http://localhost:8000/docs`

## 9. Contenedores

Se utiliza Docker Compose para ejecutar los servicios del proyecto:

- **db:** contenedor de PostgreSQL.
- **api:** contenedor de la aplicación FastAPI.
- **pgadmin:** herramienta gráfica para administrar la base de datos.

## 10. Instalación y ejecución

### Requisitos previos

- Docker.
- Docker Compose.

### Clonar el repositorio

```bash
git clone https://github.com/mari26-pixel/papeleria-pos.git
cd papeleria-pos
```

### Configurar las variables de entorno

Crear el archivo `.env` a partir del ejemplo:

```bash
cp .env.example .env
```

Editar el archivo `.env` y establecer las contraseñas correspondientes.

### Iniciar los contenedores

```bash
docker compose up -d
```

### Acceder a los servicios

- API y Swagger: `http://localhost:8000/docs`
- pgAdmin: `http://localhost:5050`

### Detener los contenedores

```bash
docker compose down
```

Para iniciarlos nuevamente:

```bash
docker compose up -d
```

## 11. Autoría

Proyecto académico desarrollado para la asignatura de Bases de Datos.

Repositorio de GitHub:

https://github.com/mari26-pixel/papeleria-pos
