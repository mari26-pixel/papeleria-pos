
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from productos import (
    mostrar_productos,
    registrar_producto,
    modificar_precio,
    eliminar_producto
)

from proveedores import (
    mostrar_proveedores,
    registrar_proveedor,
    modificar_proveedor,
    eliminar_proveedor
)
from clientes import (
    mostrar_clientes,
    registrar_cliente,
    modificar_cliente,
    eliminar_cliente
)
from ventas import mostrar_ventas, registrar_venta

app = FastAPI(
    title="Papeleria POS",
    description="API para administrar una papeleria",
    version="1.0.0"
)


# Modelo para registrar productos
class Producto(BaseModel):
    nombre: str
    precio: float
    stock: int
    id_proveedor: int


# Modelo para modificar el precio
class ActualizarPrecio(BaseModel):
    nuevo_precio: float

class Proveedor(BaseModel):
    nombre: str
    telefono: str
    direccion: str


class ActualizarProveedor(BaseModel):
    nuevo_nombre: str
    telefono: str
    direccion: str

class Cliente(BaseModel):
    nombre: str
    telefono: str
    correo: str


class ActualizarCliente(BaseModel):
    nombre: str
    telefono: str
    correo: str

class ProductoVenta(BaseModel):
    id_producto: int
    cantidad: int


class Venta(BaseModel):
    id_cliente: int
    productos: list[ProductoVenta] 



@app.get("/")
def inicio():
    return {
        "mensaje": "Bienvenido al sistema Papeleria POS"
    }


# READ
@app.get("/productos")
def listar_productos():
    return mostrar_productos()


# CREATE
@app.post("/productos")
def crear_producto(producto: Producto):
    registrar_producto(
        producto.nombre,
        producto.precio,
        producto.stock,
        producto.id_proveedor
    )

    return {"mensaje": "Producto registrado correctamente"}


# UPDATE
@app.put("/productos/{id_producto}")
def actualizar_producto(id_producto: int, datos: ActualizarPrecio):
    filas = modificar_precio(id_producto, datos.nuevo_precio)

    if filas == 0:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado"
        )

    return {"mensaje": "Precio actualizado correctamente"}


# DELETE
@app.delete("/productos/{id_producto}")
def borrar_producto(id_producto: int):
    filas = eliminar_producto(id_producto)

    if filas == 0:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado"
        )

    return {"mensaje": "Producto eliminado correctamente"}


@app.get("/proveedores")
def listar_proveedores():
    return mostrar_proveedores()

# POST: Registrar proveedor
@app.post("/proveedores")
def crear_proveedor(proveedor: Proveedor):
    registrar_proveedor(
        proveedor.nombre,
        proveedor.telefono,
        proveedor.direccion
    )
    return {"mensaje": "Proveedor registrado correctamente"}


# PUT: Actualizar proveedor
@app.put("/proveedores/{id_proveedor}")
def actualizar_proveedor(id_proveedor: int, datos: ActualizarProveedor):
    filas = modificar_proveedor(
        id_proveedor,
        datos.nuevo_nombre,
        datos.telefono,
        datos.direccion
    )

    if filas == 0:
        raise HTTPException(status_code=404, detail="Proveedor no encontrado")

    return {"mensaje": "Proveedor actualizado correctamente"}


# DELETE: Eliminar proveedor
@app.delete("/proveedores/{id_proveedor}")
def borrar_proveedor(id_proveedor: int):
    filas = eliminar_proveedor(id_proveedor)

    if filas == 0:
        raise HTTPException(status_code=404, detail="Proveedor no encontrado")

    return {"mensaje": "Proveedor eliminado correctamente"}

@app.get("/clientes")
def listar_clientes():
    return mostrar_clientes()

# POST: Registrar cliente
@app.post("/clientes")
def crear_cliente(cliente: Cliente):
    registrar_cliente(
        cliente.nombre,
        cliente.telefono,
        cliente.correo
    )
    return {"mensaje": "Cliente registrado correctamente"}


# PUT: Actualizar cliente
@app.put("/clientes/{id_cliente}")
def actualizar_cliente(id_cliente: int, datos: ActualizarCliente):
    filas = modificar_cliente(
        id_cliente,
        datos.nombre,
        datos.telefono,
        datos.correo
    )

    if filas == 0:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")

    return {"mensaje": "Cliente actualizado correctamente"}


# DELETE: Eliminar cliente
@app.delete("/clientes/{id_cliente}")
def borrar_cliente(id_cliente: int):
    filas = eliminar_cliente(id_cliente)

    if filas == 0:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")

    return {"mensaje": "Cliente eliminado correctamente"}

@app.get("/ventas")
def listar_ventas():
    return mostrar_ventas()

# POST: Registrar venta
@app.post("/ventas")
def crear_venta(venta: Venta):
    lista_productos = [
        (producto.id_producto, producto.cantidad)
        for producto in venta.productos
    ]

    try:
        resultado = registrar_venta(
            venta.id_cliente,
            lista_productos
        )
        return {
            "mensaje": "Venta registrada correctamente",
            **resultado
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="No se pudo registrar la venta"
        )
