# Nombres de los trabajadores
trabajadores = ["Juan", "Ana", "Luis", "Maria"]

# Lista para guardar las horas
matriz_trabajadores = []

# Preguntar las horas día a día
for nombre in trabajadores:
    horas = []
    for dia in ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]:
        hora = int(input(f"{nombre}, ¿cuántas horas trabajó el {dia}? "))
        horas.append(hora)
    matriz_trabajadores.append([nombre] + horas)

# Función para calcular horas y clasificación
def calcular_horas(fila):
    nombre = fila[0]
    total_horas = sum(fila[1:])
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"
    return nombre, total_horas, clasificacion

# Imprimir resultados
print("====================================")
print("REPORTE DE HORAS SEMANALES")
print("====================================\n")

for trabajadores in matriz_trabajadores:
    nombre, total, estado = calcular_horas(trabajadores)
    print("Nombre del trabajadores:", nombre)
    print("Total de horas trabajadas:", total)
    print("Clasificación:", estado)
    print("------------------------------------")