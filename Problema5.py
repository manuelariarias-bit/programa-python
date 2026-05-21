# Matriz de recursos y horas trabajadas
recursos = [
    ["Ana", 8, 8, 9, 8, 8],
    ["Carlos", 10, 9, 8, 9, 10],
    ["Luisa", 7, 8, 8, 7, 8],
    ["Pedro", 9, 9, 9, 8, 9]
]

# Función para calcular horas y clasificar jornada
def calcular_horas(recurso):

    nombre = recurso[0]
    horas = recurso[1:]

    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return nombre, total, clasificacion


# Mostrar resultados
for recurso in recursos:

    nombre, total, clasificacion = calcular_horas(recurso)

    print("Nombre:", nombre)
    print("Total de horas:", total)
    print("Clasificación:", clasificacion)
    print("---------------------------")