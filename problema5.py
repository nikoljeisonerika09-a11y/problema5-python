def calcular_horas(horas):
    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion
empleados = [
    ["Juan", 8, 8, 8, 8, 8],
    ["María", 9, 8, 9, 8, 9],
    ["Pedro", 6, 7, 8, 7, 6],
    ["Ana", 10, 9, 8, 9, 10]]
for empleado in empleados:
    nombre = empleado[0]
    horas = empleado[1:]
    total, clasificacion = calcular_horas(horas)

    print("Nombre:", nombre)
    print("Total de horas:", total)
    print("Clasificación:", clasificacion)
    print("-------------------------")