from ventas import *
from clientes import *
from proveedores import *
from productos import *

while True:

    print("\n===== PAPELERIA =====")
    print("1. Registrar producto")
    print("2. Mostrar productos")
    print("3. Modificar precio")
    print("4. Eliminar producto")
    print("5. Salir")
    print("6. Registrar proveedor")
    print("7. Mostrar proveedores")
    print("8. Modificar proveedor")
    print("9. Eliminar proveedor")
    print("10. Registrar cliente")
    print("11. Mostrar clientes")
    print("12. Modificar clientes")
    print("13. Eliminar cliente")
    print("14. Registrar venta")
    print("15. Mostrar ventas")


    opcion = input("Selecciona una opcion: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        precio = float(input("Precio: "))
        stock = int(input("Existencias: "))
        proveedor = int(input("ID proveedor: "))

        registrar_producto(nombre, precio, stock, proveedor)

    elif opcion == "2":
        mostrar_productos()

    elif opcion == "3":
        id_producto = int(input("ID del producto: "))
        precio = float(input("Nuevo precio: "))

        modificar_precio(id_producto, precio)

    elif opcion == "4":
        id_producto = int(input("ID del producto: "))
        eliminar_producto(id_producto)

    elif opcion == "5":
        print("Hasta luego")
        break

    elif opcion == "6":
        nombre = input("Nombre: ")
        telefono = input("Telefono: ")
        direccion = input("Direccion: ")
        registrar_proveedor(nombre, telefono, direccion)

    elif opcion == "7":
        mostrar_proveedores()

    elif opcion == "8":
        id_proveedor = int(input("ID del proveedor: "))
        nombre = input("Nuevo nombre: ")
        telefono = input("Nuevo telefono: ")
        direccion = input("Nueva direccion: ")
        modificar_proveedor(id_proveedor, nombre, telefono, direccion)

    elif opcion == "9":
        id_proveedor = int(input("ID del proveedor: "))
        eliminar_proveedor(id_proveedor)

    elif opcion == "10":
        nombre = input("Nombre: ")
        telefono = input("Telefono: ")
        correo = input("Correo: ")
        registrar_cliente(nombre, telefono, correo)

    elif opcion == "11":
        clientes = mostrar_clientes()

        for cliente in clientes:
            print(cliente)

    elif opcion == "12":
        id_cliente = int(input("ID del cliente: "))
        nombre = input("Nuevo nombre: ")
        telefono = input("Nuevo telefono: ")
        correo = input("Nuevo correo: ")
        modificar_cliente(id_cliente, nombre, telefono, correo)

    elif opcion == "13":
        id_cliente = int(input("ID del cliente: "))
        eliminar_cliente(id_cliente)
   
    elif opcion == "14":
        id_cliente = int(input("ID del cliente: "))

        cantidad_productos = int(input("Cuantos productos diferentes comprara: "))

        lista_productos = []

        for i in range(cantidad_productos):
            print("\nProducto", i + 1)

            id_producto = int(input("ID del producto: "))
            cantidad = int(input("Cantidad: "))

            lista_productos.append((id_producto, cantidad))

        registrar_venta(id_cliente, lista_productos)

    elif opcion == "15":
        ventas = mostrar_ventas()

        for venta in ventas:
            print(venta)
    else:
        print("Opcion no valida")
