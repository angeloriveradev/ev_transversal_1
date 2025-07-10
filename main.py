from funciones import *

while True:
    print("""
    *** MENU PRINCIPAL ***
    1. Stock marca.
    2. Búsqueda por precio.
    3. Eliminar producto.
    4. Salir.
          """)

    while True:
        try:
            opcion = int(input("Ingrese una opcion: "))
            break
        except ValueError:
            print("Debe seleccionar una opción válida!!")
    
    if opcion == 1:
        marca = input("Ingrese la marca para buscar stock: ")
        stock_marca(marca)
    elif opcion == 2:
        while True:
            try:
                p_min = int(input("Ingrese el rango minimo del precio del producto: "))
                p_max = int(input("Ingrese el rango maximo del precio del producto: "))
                break
            except ValueError:
                print("Debe ingresar valores enteros!!\n")
        busqueda_precio(p_min, p_max)
    elif opcion == 3:
        while True:
            modelo = input("Ingrese el modelo que desea eliminar: ")
            eliminar_producto(modelo)
            opcion = input("¿Desea borrar otro producto?: (si/no): ")
            if opcion == "no":
                break
    elif opcion == 4:
        print("\nPrograma finalizado.\n")
        break
    elif opcion == 5:
        imprimir_lista()
    else:
        print("\nIngrese una opcion dentro del menú.")