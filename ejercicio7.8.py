

def menu():
    while True:
        print("\n📋 MENÚ PRINCIPAL")
        print("a. Mostrar productos")
        print("b. Solicitar stock")
        print("c. Modificar stock de producto exitente")
        print("d. Agregar productos nuevos")
        print("e. Fin del programa")
        
        opcion = input("Ingrese la opción que desea: ").lower()
        if opcion=="a":
           Mostrar_Producto(Productos) 
        elif opcion=="b":
            buscar_producto(Productos)
        elif opcion=="c":
            buscar_modidicar_stock(Productos)
        elif opcion=="d":
            Agregar_nuevoProducto(Productos)
            
        elif opcion=="e":
            Mostrar_Producto(Productos)
            break
        else:
            print("Opción inválida. Intente nuevamente.")  

 
#Funcion para solitar stock       

def sol_stock(Productos):
    Producto_buscado=input("Ingrese el producto que desea buscar: ").lower()
    datos_buscados=[]

    for nombre in Productos: # Recorremos cada clave del diccionario (nombre del producto)
        if Producto_buscado in nombre.lower():# Si la palabra ingresada está dentro del nombre del producto (comparando en minúsculas)
            datos_buscados.append((nombre,Productos[nombre]))
    return datos_buscados        

#Funcion para buscar productos
def buscar_producto(Productos):
    datos_buscados=sol_stock(Productos)
    if datos_buscados:
        print("Coincidencias encontradas: ")
        for nombre,datos in datos_buscados: #Recorre el nombre y los datos y los compara con los datos buscados
            print(f"El Producto {nombre} tiene en stock: {datos["stock"]}")
    else:
        print("No se encontro ninguna coicidencia")
    
#Funcion para modificar el stock
def buscar_modidicar_stock(Productos):
    datos_buscados=sol_stock(Productos)
    if datos_buscados:
        print("Coincidencias encontradas: ")
        for nombre,datos in datos_buscados: #Recorre el nombre y los datos y los compara con los datos buscados
            print(f"El Producto {nombre} tiene en stock: {datos["stock"]}")
            opcion1=input("Desea modificar el producto? s: si.\n Otra letra: no: ").lower()
            if opcion1=="s":
                cambiar_stock(Productos,nombre)
    else:
        print("No se encontro ninguna coicidencia")

#Funcion para cambiar el stock
def cambiar_stock(Productos,nombre):   
    print("Ingrese la opcion deseada")
    
    try:
        opcion2 = int(input("1.Disminuir stock. Otro número: Sumar stock: "))
        if opcion2==1:
            while True:
                
                cantidad=int(input("Ingrese la cantidad que desea dismunir: "))
                if cantidad>0:
                    Productos[nombre]["stock"]-=cantidad
                    break
                else:
                    print("Ingrese una cantidad mayor a 0")
                    continue
        else:
                while True:
                    cantidad=int(input("Ingrese la cantidad que desea sumar: "))
                    if cantidad>0:
                        Productos[nombre]["stock"]+=cantidad
                        break
                    else:
                        print("Ingrese una cantidad mayor a 0")
                        continue
    except ValueError:
        print("Por favor, ingresá un número válido.")
        return

#Funcion para Agregar nuevo producto
def Agregar_nuevoProducto(Productos):
    nuevo_Producto=input("Ingrese el nuevo producto: ")
    if nuevo_Producto in Productos:
        print("Ese producto ya existe.")
        menu()
    else:
        stock_nuevo=int(input("Ingrese el stock: "))
        while True:
            if stock_nuevo>0:
                Productos[nuevo_Producto] = {"stock": stock_nuevo}
                print(" Producto agregado.")
                break
            else:
                print("Ingresar numero mayor a 0")
                continue

#Funcion para mostrar poductos con su stock     
def Mostrar_Producto(Productos):
    for nombre, datos in Productos.items():
        nombre_formateado = nombre.ljust(40, ' ')  # Alinea el nombre a 40 caracteres
        stock = datos["stock"]
        print(f"{nombre_formateado} | {stock}")


#-----------------Programa Principal-------------------------------------------------

Productos={"Paquetes de pan de pancho x 12":{"stock":30}, "Paquetes de pan de hamburguesa x 12":{"stock":25},"Paquetes de pan de lomo x12":{"stock":15}
 ,"Kg de harina":{"stock":10},"Paquetes de salchicas":{"stock":30},"Aceites de 5 litros":{"stock":7},"Pack de 10 paquetes de sal":{"stock": 6},
 "Pack de 12 botellas de salsa":{"stock":5}, "Caja de medallones de hamburguesas x 20":{"stock":2},"Kg de queso muzzarela":{"stock":3}
 ,"Kg de jamos cocido":{"stock":2},"Maple de huevos":{"stock":6},"Mayonesa x 3kg":{"stock":5},"Ketchup x 3kg":{"stock":5},"Salsa golf x 3kg":{"stock":5},"Mostaza x 3kg":{"stock":5},"Kg de papas":{"stock":10}}

menu()