from conexion import conectar
import psycopg2


# CREATE: Registrar una venta
def registrar_venta(id_cliente, lista_productos):

    conexion = conectar()
    cursor = conexion.cursor()

    try:
        # Verificar que el cliente exista
        cursor.execute(
            "SELECT id_cliente FROM clientes WHERE id_cliente = %s",
            (id_cliente,)
        )

        if cursor.fetchone() is None:
            print("Error: el cliente no existe.")
            conexion.rollback()
            return

        if not lista_productos:
            print("Error: la venta no tiene productos.")
            conexion.rollback()
            return

        total = 0
        detalles = []

        # Consultar productos y verificar existencias
        for id_producto, cantidad in lista_productos:

            if cantidad <= 0:
                raise ValueError("La cantidad debe ser mayor que cero.")

            cursor.execute("""
                SELECT precio, stock
                FROM productos
                WHERE id_producto = %s
                FOR UPDATE
            """, (id_producto,))

            producto = cursor.fetchone()

            if producto is None:
                raise ValueError(
                    f"No existe el producto con ID {id_producto}."
                )

            precio, stock = producto

            if stock < cantidad:
                raise ValueError(
                    f"No hay suficientes existencias del producto {id_producto}."
                )

            subtotal = precio * cantidad
            total += subtotal

            detalles.append(
                (id_producto, cantidad, subtotal)
            )

        # Guardar la venta principal
        cursor.execute("""
            INSERT INTO ventas (total, id_cliente)
            VALUES (%s, %s)
            RETURNING id_venta
        """, (total, id_cliente))

        id_venta = cursor.fetchone()[0]

        # Guardar detalles y descontar inventario
        for id_producto, cantidad, subtotal in detalles:

            cursor.execute("""
                INSERT INTO detalle_venta
                (id_venta, id_producto, cantidad, subtotal)
                VALUES (%s, %s, %s, %s)
            """, (id_venta, id_producto, cantidad, subtotal))

            cursor.execute("""
                UPDATE productos
                SET stock = stock - %s
                WHERE id_producto = %s
            """, (cantidad, id_producto))

        # Confirmar todos los cambios
        conexion.commit()

        return {
            "id_venta": id_venta,
            "total": float(total)
        }

    except Exception:
        conexion.rollback()
        raise

    finally:
        cursor.close()
        conexion.close()


# READ: Mostrar todas las ventas
def mostrar_ventas():

    conexion = conectar()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            SELECT v.id_venta, v.fecha, c.nombre, v.total
            FROM ventas v
            INNER JOIN clientes c
            ON v.id_cliente = c.id_cliente
            ORDER BY v.id_venta
        """)

        ventas = cursor.fetchall()

        return ventas

    finally:
        cursor.close()
        conexion.close()
