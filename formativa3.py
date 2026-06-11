# triage y monitoreo
nombres, edades, ritmos_cardiacos = [], [], []
alertas, triages, diagnosticos = [], [], []

def mostrar_lista():
    for i in range(len(nombres)):
        print(f"  {i + 1}. {nombres[i]}")

def seleccionar_paciente(titulo):
    if len(nombres) == 0:
        print("\nNo hay pacientes registrados.")
        return -1
    print(f"\n--- {titulo} ---")
    mostrar_lista()
    idx = int(input("Seleccione el número del paciente: ")) - 1
    if idx < 0 or idx >= len(nombres):
        print("Índice no válido.")
        return -1
    return idx

def registrar_paciente():
    print("\n--- Registrar Paciente ---")
    nombre = input("Ingrese el nombre del paciente: ")
    edad = int(input("Ingrese la edad del paciente: "))
    ritmo = int(input("Ingrese el ritmo cardíaco (ppm): "))
    # inserción con append
    nombres.append(nombre)
    edades.append(edad)
    ritmos_cardiacos.append(ritmo)
    alertas.append("")
    triages.append("")
    diagnosticos.append("Sin diagnóstico")
    print(f"\nPaciente '{nombre}' registrado en posición {len(nombres)}.")

def calcular_alerta_vital():
    idx = seleccionar_paciente("Calcular Alerta Vital")
    if idx == -1:
        return
    ritmo = ritmos_cardiacos[idx]
    edad = edades[idx]
    if ritmo < 60:
        desviacion = 60 - ritmo
        indice_riesgo = (desviacion / 60) * 100
    elif ritmo > 100:
        desviacion = ritmo - 100
        indice_riesgo = (desviacion / 100) * 100
    else:
        desviacion = 0
        indice_riesgo = 0
    if edad < 12 or edad > 65:
        indice_riesgo = indice_riesgo * 1.5
    if indice_riesgo == 0:
        alerta = "Sin alerta"
    elif indice_riesgo <= 20:
        alerta = "Alerta baja"
    elif indice_riesgo <= 50:
        alerta = "Alerta media"
    else:
        alerta = "Alerta alta"
    alertas[idx] = alerta
    print(f"\nPaciente: {nombres[idx]}\nRitmo: {ritmo} bpm | Rango normal: 60-100 bpm")
    print(f"Desviación: {desviacion} bpm | Índice de riesgo: {indice_riesgo:.1f}%")
    print(f"Alerta vital: {alerta}")

def asignar_triage():
    idx = seleccionar_paciente("Asignar Triage")
    if idx == -1:
        return
    alerta = alertas[idx]
    if alerta == "":
        print("Primero debe calcular la alerta vital (opción 2).")
        return
    # clasificación triage
    if alerta == "Sin alerta" or alerta == "Alerta baja":
        triage, color, desc = "Normal", "Verde", "No presenta riesgo inmediato."
    elif alerta == "Alerta media":
        triage, color, desc = "Observación", "Amarillo", "Requiere monitoreo continuo."
    else:
        triage, color, desc = "Crítico", "Rojo", "Requiere atención inmediata."
    triages[idx] = triage
    print(f"\nPaciente: {nombres[idx]} | Alerta: {alerta}")
    print(f"Triage: {triage} ({color}) - {desc}")

def buscar_paciente():
    if len(nombres) == 0:
        print("\nNo hay pacientes registrados.")
        return
    print("\n--- Buscar Paciente ---")
    busqueda = input("Ingrese el nombre a buscar: ")
    encontrado = False
    # búsqueda en listas
    for i in range(len(nombres)):
        if busqueda.lower() in nombres[i].lower():
            encontrado = True
            print(f"\n  Paciente #{i+1}: {nombres[i]} | Edad: {edades[i]} | Ritmo: {ritmos_cardiacos[i]} bpm")
            print(f"  Alerta: {alertas[i] or 'No calculada'} | Triage: {triages[i] or 'No asignado'} | Diag: {diagnosticos[i]}")
    if not encontrado:
        print(f"\nNo se encontró paciente con nombre '{busqueda}'.")

def actualizar_diagnostico():
    idx = seleccionar_paciente("Actualizar Diagnóstico")
    if idx == -1:
        return
    print(f"\nPaciente: {nombres[idx]} | Diagnóstico actual: {diagnosticos[idx]}")
    diagnosticos[idx] = input("Ingrese el nuevo diagnóstico: ")
    print(f"Diagnóstico actualizado para '{nombres[idx]}'.")

def dar_de_alta():
    idx = seleccionar_paciente("Dar de Alta")
    if idx == -1:
        return
    nombre_alta = nombres[idx]
    # eliminación con pop
    for lista in [nombres, edades, ritmos_cardiacos, alertas, triages, diagnosticos]:
        lista.pop(idx)
    print(f"\nPaciente '{nombre_alta}' dado de alta. Restantes: {len(nombres)}")

def mostrar_pacientes_activos():
    if len(nombres) == 0:
        print("\nNo hay pacientes activos.")
        return
    print(f"\n--- Pacientes Activos ({len(nombres)}) ---")
    for i in range(len(nombres)):
        print(f"  #{i+1} {nombres[i]} | Edad: {edades[i]} | Ritmo: {ritmos_cardiacos[i]} bpm | "
              f"Alerta: {alertas[i] or 'N/A'} | Triage: {triages[i] or 'N/A'} | Diag: {diagnosticos[i]}")

print("=" * 50)
print("  SISTEMA DE TRIAGE Y MONITOREO DE URGENCIAS")
print("=" * 50)
opcion = 0
while opcion != 8:
    print("\n1.Registrar  2.Alerta Vital  3.Triage  4.Buscar")
    print("5.Diagnóstico  6.Dar Alta  7.Mostrar Activos  8.Salir")
    opcion = int(input("Opción: "))
    if opcion == 1: registrar_paciente()
    elif opcion == 2: calcular_alerta_vital()
    elif opcion == 3: asignar_triage()
    elif opcion == 4: buscar_paciente()
    elif opcion == 5: actualizar_diagnostico()
    elif opcion == 6: dar_de_alta()
    elif opcion == 7: mostrar_pacientes_activos()
    elif opcion == 8: print("\n¡Hasta pronto!")
    else: print("\nOpción no válida.")
print("=" * 50)
