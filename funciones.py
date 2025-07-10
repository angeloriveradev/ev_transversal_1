productos = {'8475HD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i5', 'Nvidia GTX1050'],
            '2175HD': ['Acer', 14, '4GB', 'SSD', '512GB', 'Intel Core i5', 'Nvidia GTX1050'],
            'JjfFHD': ['Asus', 14, '16GB', 'SSD', '256GB', 'Intel Core i7', 'Nvidia RTX2080Ti'],
            'fgdxFHD': ['HP', 15.6, '12GB', 'DD', '1T', 'Intel Core i3', 'integrada'],
            'GF75HD': ['Asus', 15.6, '12GB', 'DD', '1T', 'Intel Core i7', 'Nvidia GTX1050'],
            '123FHD': ['Acer', 14, '6GB', 'DD', '1T', 'AMD Ryzen 5', 'integrada'],
            '342FHD': ['Acer', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 7', 'Nvidia GTX1050'],
            'UWU131HD': ['Dell', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 3', 'Nvidia GTX1050']
            }

stock = {'8475HD': [387990,10], '2175HD': [327990,4], 'JjfFHD': [424990,1],
        'fgdxFHD': [664990,21], '123FHD': [290890,32], '342FHD': [444990,7],
        'GF75HD': [749990,2], 'UWU131HD': [349990,1]
        }

def stock_marca(marca):
    encontrado = False
    contador = 0
    for modelo in productos:
        nombre_pc = productos[modelo][0]
        cantidad = stock[modelo][1]
        if marca.lower() == nombre_pc.lower():
            encontrado = True
            contador += cantidad
    if not encontrado:
        print("\nNo se existe stock de esa marca.\n")
    else:
        print(f"El stock es: {contador}")

def busqueda_precio(p_min, p_max):
    encontrado = False
    rango_modelos = []
    for modelo in stock:
        precio = stock[modelo][0]
        cantidad = stock[modelo][1]
        marca = productos[modelo][0]
        codigo_modelo = modelo
        if precio >= p_min and precio <= p_max and cantidad > 0:
            rango_modelos.append([marca, codigo_modelo])
            encontrado = True
    if not encontrado:
        print("\nNo hay notebooks en ese rango de precios.")
    else:
        lista_ordenada = sorted(rango_modelos)
        print("\nLos notebooks entre los precios consultas son:")
        for lista in lista_ordenada:
            marca = lista[0]
            codigo_modelo = lista[1]
            print(f"Marca: {marca} -- Modelo: {codigo_modelo}")


def eliminar_producto(modelo):
    encontrado = False
    modelo_note = modelo.lower()
    for i in productos:
        if modelo_note == i.lower():
            del productos[i]
            del stock[i]
            encontrado = True
            print("Producto eliminado!!")
            break
    if not encontrado:
        print("No se existe stock de esa marca.")

def imprimir_lista():
    for i in productos:
        modelo = productos[i]
        cantidad = stock[i]
        print(f"Modelo: {modelo} - Stock: {cantidad}")