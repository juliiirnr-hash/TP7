paises_sudamerica = {
    "Argentina": "Buenos Aires",
    "Bolivia": "Sucre",  # La Paz es sede de gobierno
    "Brasil": "Brasilia",
    "Chile": "Santiago de Chile",
    "Colombia": "Bogotá",
    "Ecuador": "Quito",
    "Guyana": "Georgetown",
    "Paraguay": "Asunción",
    "Perú": "Lima",
    "Surinam": "Paramaribo",
    "Uruguay": "Montevideo",
    "Venezuela": "Caracas"
}
print(paises_sudamerica)
paises_sudamerica_invertido={valor:clave for clave, valor in paises_sudamerica.items()}
print(paises_sudamerica_invertido)