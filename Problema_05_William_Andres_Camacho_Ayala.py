
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación - 213022
# Fase 5 - Evaluación Final POA
# Estudiante: William Andrés Camacho Ayala
# Grupo: 1091
# Programa: Ingeniería Electrónica
# Problema 5: Cálculo y clasificación de jornadas laborales


# Matriz de trabajadores y horas laborales
# Nombre, lunes, martes, miércoles, jueves y viernes

datos_trabajadores = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["Ana", 9, 8, 9, 8, 9],
    ["Luis", 7, 8, 7, 8, 7],
    ["Marta", 10, 9, 8, 9, 9]
]

# Límite de horas semanales
LIMITE_HORAS = 40


# Función para calcular y clasificar la jornada laboral

def calcular_jornada(horas_diarias):

    total_horas = 0

    # Acumular las horas trabajadas durante la semana
    for hora in horas_diarias:
        total_horas = total_horas + hora

    # Clasificar la jornada según el total de horas
    if total_horas > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


# Programa principal

print("==============================================")
print("    CONTROL DE JORNADAS LABORALES SEMANALES")
print("==============================================")

# Recorrer la matriz de trabajadores
for trabajador in datos_trabajadores:

    nombre = trabajador[0]
    horas_diarias = trabajador[1:6]

    # Llamar a la función
    total_horas, clasificacion = calcular_jornada(horas_diarias)

    # Mostrar los resultados
    print(f"Trabajador: {nombre}")
    print(f"Total de horas semanales: {total_horas}")
    print(f"Clasificación: {clasificacion}")
    print("----------------------------------------------")
