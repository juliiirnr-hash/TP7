frase=input("Ingrese una frase: ")
lista_de_palabras=frase.split()
palabras_unicas=set(lista_de_palabras)
print(palabras_unicas)
conteo={}
for palabra in lista_de_palabras:
    if palabra in conteo:
        conteo[palabra]+=1
    else:
        conteo[palabra]=1

print(conteo)
