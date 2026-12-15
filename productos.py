from conexion import conectar 


# CREATE: registrar producto
def registrar_producto(nombre, precio, stock, proveedor):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO productos
        (nombre, precio, stock, id_proveedor)
        VALUES (%s, %s, %s, %s)
    """, (nombre, precio, stock, proveedor))

    conexion.commit()
    cursor.close()
    conexion.close()

    print("Producto registrado correctamente")


# READ: mostrar productos
def mostrar_productos():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos")

    productos = cursor.fetchall()


    for producto in productos:
        print(producto)

    cursor.close()
    conexion.close()
    
    return productos

# UPDATE: modificar precio
def modificar_precio(id_producto, nuevo_precio):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE productos
        SET precio = %s
        WHERE id_producto = %s
    """, (nuevo_precio, id_producto))

    conexion.commit()

    filas = cursor.rowcount

    print("Precio actualizado:", cursor.rowcount)

    cursor.close()
    conexion.close()

    return filas


# DELETE: eliminar producto
def eliminar_producto(id_producto):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        DELETE FROM productos
        WHERE id_producto = %s
    """, (id_producto,))

    conexion.commit()

    filas = cursor.rowcount

    print("Productos eliminados:", cursor.rowcount)

    cursor.close()
    conexion.close()
    
    return filas
