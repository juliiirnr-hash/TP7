#Funcion para agregar los nombres, sus notas y promedio

def lista_alumnos(alumno,alumnos,alumnos_con_promedio):
 for i in range(3):
    nombre=input(f"Ingrese nombre de alumno {i+1}:")
    alumno.append(nombre) #Agregamos el nombre a la lista de alumno
    notas=[] #vaciamos la lista
    for j in range(3):
       while True:
        nota=int(input(f"Ingrese nota {j+1}: "))
        if 0<=nota<=10: #Las notas ingresadas deben ser del 0 al 10
         notas.append(nota) #Agregamos la nota a la lista
         break
        else:
          print("Debe ingresar una nota mayor a cero o menor a 10")
          continue
    tupla_notas=tuple(notas) #Convertimos la lista en una tupla
    alumnos[nombre]=tupla_notas #Agregamos en el diccionario alumnos {nombre:tupla}
    promedio_de_notas(tupla_notas) #Llamamos a la funcion para calcular el promedio
    alumnos_con_promedio[nombre]=promedio_de_notas(tupla_notas) #Creamos otro diccionario para mostrar los promedios 


    
#Funcion para promedio de notas    

def promedio_de_notas(tupla_notas):
  promedio=sum(tupla_notas)/3
  return promedio

#-----------------------PROGRAMA PRINCIPAL------------------------------

alumnos={} #Creamos el diccionario alumnos para agregar la clave valor 
alumno=[] #cramos una lista para que el usuario ingrese el nombre y se agreguen a la lista. Luego lo convinaremos con la tupla de notas y promedio

alumnos_con_promedio={} #Diccionario para el nombre y sus respectivos promedios

lista_alumnos(alumno,alumnos, alumnos_con_promedio)
print("Notas de los alumnos")
print(alumnos)
print("Promedio de las notas de los alumnos")
print(alumnos_con_promedio)
   

