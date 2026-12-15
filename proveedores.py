from conexion import conectar


# CREATE: Registrar proveedor
def registrar_proveedor(nombre, telefono, direccion):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO proveedores (nombre, telefono, direccion)
        VALUES (%s, %s, %s)
    """, (nombre, telefono, direccion))

    conexion.commit()
    cursor.close()
    conexion.close()

    print("Proveedor registrado correctamente.")


# READ: Mostrar proveedores
def mostrar_proveedores():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM proveedores ORDER BY id_proveedor")

    proveedores = cursor.fetchall()


    for proveedor in proveedores:
        print(proveedor)

    cursor.close()
    conexion.close()

    return proveedores

# UPDATE: Modificar proveedor
# UPDATE: Modificar proveedor
def modificar_proveedor(id_proveedor, nuevo_nombre, telefono, direccion):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE proveedores
        SET nombre = %s, telefono = %s, direccion = %s
        WHERE id_proveedor = %s
    """, (nuevo_nombre, telefono, direccion, id_proveedor))

    conexion.commit()
    filas = cursor.rowcount

    cursor.close()
    conexion.close()

    return filas

# DELETE: Eliminar proveedor
# DELETE: Eliminar proveedor
def eliminar_proveedor(id_proveedor):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        DELETE FROM proveedores
        WHERE id_proveedor = %s
    """, (id_proveedor,))

    conexion.commit()
    filas = cursor.rowcount

    cursor.close()
    conexion.close()

    return filas
