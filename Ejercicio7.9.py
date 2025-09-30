def pedir_dia(dias_validos):
     while True:
        dia = input("Ingresá un día de la semana: ").strip().lower()
        if dia in dias_validos:
            return dia
        else:
            print("❌ Día inválido. Probá con lunes, martes, etc.")

def pedir_horario():
    while True:
        horario = input("Ingresá un horario en formato HH:MM (24 horas): ").strip()
        try:
            datetime.datetime.strptime(horario, "%H:%M")
            return horario
        except ValueError:
            print("❌ Horario inválido. Usá el formato 24 horas, por ejemplo 14:30.")
        
def consultar_agenda(agenda,dias_validos):
    print("Ingresar el dia que desea buscar")
    dia_buscado=pedir_dia(dias_validos)
    print("Ingresar el dia que desea buscar")
    horario_buscado=pedir_horario()
    tupla_nueva=(dia_buscado,horario_buscado)
    if tupla_nueva in agenda:
        print(f"✅ El {dia_buscado} a las {horario_buscado} tiene: {agenda[tupla_nueva]}")
    else:
        print("❌ El día y el horario ingresado no se encuentra en la agenda.")





print("Bienvenido a su agenda personal 📅")
import datetime
agenda={}
nombre_lista=[] #Lista para agregar el nombre de la actividad
fecha=() #Tupla para las fechas
fecha_lista=[]
dias_validos = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"] #Lista de dias validos
numero_actividades=int(input("Ingrese la cantidad de actividades que desea agendar: "))
for i in range(numero_actividades):
    Nombre_de_actividad=input("Ingrese el nombre de la actividad: ")
    nombre_lista.append(nombre_lista)
    fecha_lista=[]
    dia_v=pedir_dia(dias_validos)
    horario=pedir_horario()
    tupla_fecha = (dia_v, horario)
    agenda[tupla_fecha] = Nombre_de_actividad

print(agenda)
consultar_agenda(agenda,dias_validos)


    



