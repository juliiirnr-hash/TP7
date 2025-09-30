#Dados dos sets
aprobados_en_parcial_1={1,2,3,6,8,9,12,13,15,20}
aprobados_en_parcial_2={1,2,3,7,9,12,14,15,16,17,18,19}
aprobados_p1yp2=aprobados_en_parcial_1 & aprobados_en_parcial_2 #Interseccion de dos conjuntos
aprobados_p1op2=aprobados_en_parcial_1 ^ aprobados_en_parcial_2 # Diferencia simetrica
aprobados_almenos_unparcial=aprobados_en_parcial_1 | aprobados_en_parcial_2 #union de dos conjuntos
print(f"Alumnos que aparobaron el Parcial 1: {aprobados_en_parcial_1}")
print(f"Alumnos que aparobaron el Parcial 2: {aprobados_en_parcial_2}")
print(f"Alumnos que aprobaron ambos paraciales: {aprobados_p1yp2}")
print(f"Alumnos que aprobaron un paracial: {aprobados_p1op2}")
print(f"Alumnos que aprobaron al menos un paraciales: {aprobados_almenos_unparcial}")

