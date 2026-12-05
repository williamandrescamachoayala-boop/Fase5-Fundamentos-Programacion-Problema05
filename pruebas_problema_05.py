
# Fase 5 - Evaluación Final POA
# Problema 5 - Pruebas complementarias

from Problema_05_William_Andres_Camacho_Ayala import calcular_jornada

# Datos para comprobar los casos límite
casos_prueba = [
    ["Caso 1", [8, 8, 8, 8, 7]],
    ["Caso 2", [8, 8, 8, 8, 8]],
    ["Caso 3", [8, 8, 8, 8, 9]],
    ["Caso 4", [0, 0, 0, 0, 0]]
]

print("\n==============================================")
print("       PRUEBAS DE CASOS LIMITE")
print("==============================================")

for caso in casos_prueba:

    nombre_caso = caso[0]
    horas_diarias = caso[1]

    total_horas, clasificacion = calcular_jornada(horas_diarias)

    print(f"Prueba: {nombre_caso}")
    print(f"Horas diarias: {horas_diarias}")
    print(f"Total semanal: {total_horas}")
    print(f"Clasificación: {clasificacion}")
    print("----------------------------------------------")
