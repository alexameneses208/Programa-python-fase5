# ---------------------------------------------------
# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación
# Problema 5 - Control de horas semanales
# Estudiante: Alexandra Meneses Espinosa
# Grupo: 213022_657
# ---------------------------------------------------

# Matriz con nombre y horas trabajadas de lunes a viernes
recursos = [
    ["Carlos", 8, 8, 9, 8, 10],
    ["Ana", 7, 8, 8, 7, 8],
    ["Luis", 9, 9, 9, 8, 9],
    ["Marta", 6, 7, 8, 7, 6]
]

# Función para calcular total de horas y clasificación
def calcular_horas(horas):

    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion


# Función principal
def main():

    print("REPORTE DE HORAS SEMANALES\n")

    for recurso in recursos:

        nombre = recurso[0]
        horas = recurso[1:]

        total, clasificacion = calcular_horas(horas)

        print("Nombre:", nombre)
        print("Total horas:", total)
        print("Clasificación:", clasificacion)
        print("---------------------------")


# Ejecutar programa
main()