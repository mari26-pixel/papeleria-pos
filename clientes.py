from conexion import conectar


# CREATE: Registrar cliente
def registrar_cliente(nombre, telefono, correo):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO clientes (nombre, telefono, correo)
        VALUES (%s, %s, %s)
    """, (nombre, telefono, correo))

    conexion.commit()
    cursor.close()
    conexion.close()

    print("Cliente registrado correctamente.")


# READ: Mostrar clientes
def mostrar_clientes():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM clientes ORDER BY id_cliente")

    clientes = cursor.fetchall()

    cursor.close()
    conexion.close()

    return clientes

# UPDATE: Modificar cliente
def modificar_cliente(id_cliente, nombre, telefono, correo):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE clientes
        SET nombre = %s, telefono = %s, correo = %s
        WHERE id_cliente = %s
    """, (nombre, telefono, correo, id_cliente))

    conexion.commit()
    filas = cursor.rowcount

    cursor.close()
    conexion.close()

    return filas


# DELETE: Eliminar cliente
def eliminar_cliente(id_cliente):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        DELETE FROM clientes
        WHERE id_cliente = %s
    """, (id_cliente,))

    conexion.commit()
    filas = cursor.rowcount

    cursor.close()
    conexion.close()

    return filas
