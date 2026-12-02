# Desarrollo de Situación Problemica 5

# Nombre del estudiante: Jorge Andrés Rodriguez Salavarrieta
# Grupo:925
# Programa: Ingeniería de Telecomunicaciones (Resolución 15494)
# Código fuente: Autoria propia
# Inicio fijando un mensaje de bienvenida para el equipo o recursos requeridos para el desarrollo del ejercicio, en este caso 4.

print("Hola estimado colaborador, en este momento se solicita de manera pertinente que digite la cantidad de horas laboradas a lo largo de la semana.")
print("Por favor ingrese la cantidad de horas laboradas día a día: ")

#De acuerdo a los requerimientos del ejercicio establezco la lista de días de la semana.

dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

#Fijo la fórmula para realizar la clasificación de la jornada, lo anterior con la sumatoria de horas por recurso.

def suma_horas(fila):
    total = sum(fila[1:])
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return total, clasificacion

#Genero la matriz que se encargará de capturar los datos por cada recurso, en este caso el nombre del colaborador y sus 5 datos (horas trabajadas).

matriz = []

for i in range (4):
    fila = []
    nombre = input("Nombre del colaborador: ")
    fila.append(nombre)
    # Genero la prueba para cada uno de los recursos con el fin de obtener mensajes en pantalla claros y capturar información de manera precisa.
    for dia in dias:
        horas = float(input(f"Ingrese las horas trabajadas el {dia}: "))
        fila.append(horas)
    matriz.append(fila)
    #Imprimo los datos esto como requerimiento general del la situación probl{emica.
print("\n--- Resumen Semanal por recurso ---")
for fila in matriz:
    total, clasificacion = suma_horas(fila)
    print(f"Nombre: {fila [0]}, Total horas a la semana: {total} horas, Jornada: {clasificacion}")
