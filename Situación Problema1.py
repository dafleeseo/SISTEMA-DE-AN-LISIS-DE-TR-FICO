
import csv


# ==========================================
# 1. IMPORTAR ARCHIVO CSV
# ==========================================

def leer_archivo_csv():

    with open("Datos.csv", "r", encoding="utf-8-sig") as archivo:

        reader = csv.reader(archivo)

        matriz = []

        for row in reader:
            matriz.append(row)

    return matriz


# ==========================================
# 2. CONVERTIR Y SEPARAR MATRICES
# ==========================================

def convertir_matriz(m):

    trafico = []
    accidentes = []
    dias_agregados = []

    for i in range(1, len(m)):

        try:

            # Matriz de tráfico
            registro_trafico = [
                int(m[i][4]),       # Hora
                float(m[i][7]),     # Velocidad
                float(m[i][6])      # Flujo
            ]

            trafico.append(registro_trafico)

            # Matriz de accidentes
            dia = m[i][9].strip()

            if dia != "" and dia not in dias_agregados:

                registro_accidentes = [
                    dia,
                    int(m[i][10]),  # Accidentes
                    int(m[i][11])   # Días registrados
                ]

                accidentes.append(registro_accidentes)
                dias_agregados.append(dia)

        except (ValueError, IndexError):
            continue

    return trafico, accidentes


# ==========================================
# 3. CALCULAR PROMEDIO
# ==========================================

def promedio(lista):

    if len(lista) == 0:
        return 0

    total = 0

    for numero in lista:
        total += numero

    return total / len(lista)


# ==========================================
# 4. ANALIZAR ACCIDENTES POR DIA
# ==========================================

def accidentes_por_dia(accidentes):

    resultados = []

    for registro in accidentes:

        dia = registro[0]
        total = registro[1]
        dias = registro[2]

        if dias > 0:
            resultado = total / dias
            resultados.append([dia, resultado])

    return resultados


# ==========================================
# 5. AGRUPAR DATOS POR HORA
# ==========================================

def agrupar_por_hora(trafico):

    horas = {}

    for registro in trafico:

        hora = registro[0]

        if hora not in horas:

            horas[hora] = {
                "velocidades": [],
                "flujos": []
            }

        horas[hora]["velocidades"].append(registro[1])
        horas[hora]["flujos"].append(registro[2])

    resultados = {}

    for hora in horas:

        resultados[hora] = {
            "velocidad": promedio(horas[hora]["velocidades"]),
            "flujo": promedio(horas[hora]["flujos"])
        }

    return resultados


# ==========================================
# 6. IDENTIFICAR HORAS PICO Y NO PICO
# ==========================================

def separar_horas(trafico):

    datos_hora = agrupar_por_hora(trafico)

    velocidades = []

    for hora in datos_hora:
        velocidades.append(datos_hora[hora]["velocidad"])

    general = promedio(velocidades)

    horas_pico = []
    horas_no_pico = []

    for hora in datos_hora:

        if datos_hora[hora]["velocidad"] < general:
            horas_pico.append(hora)

        else:
            horas_no_pico.append(hora)

    return horas_pico, horas_no_pico, general


# ==========================================
# 7. VELOCIDAD PROMEDIO EN HORAS NO PICO
# ==========================================

def velocidad_no_pico(trafico):

    datos_hora = agrupar_por_hora(trafico)

    horas_pico, horas_no_pico, general = separar_horas(trafico)

    velocidades = []

    for hora in horas_no_pico:
        velocidades.append(datos_hora[hora]["velocidad"])

    return promedio(velocidades)


# ==========================================
# 8. CONSULTAR FLUJO A UNA VELOCIDAD
# ==========================================

def flujo_cercano(trafico, velocidad):

    diferencia = float("inf")
    mejor = None

    for registro in trafico:

        distancia = abs(registro[1] - velocidad)

        if distancia < diferencia:

            diferencia = distancia
            mejor = registro

    return mejor


# ==========================================
# 9. CONSULTAR FLUJO EN UN RANGO
# ==========================================

def flujo_rango(trafico, minimo, maximo):

    flujos = []

    for registro in trafico:

        if minimo <= registro[1] <= maximo:
            flujos.append(registro[2])

    return promedio(flujos)


# ==========================================
# 10. CONSULTAR TRÁFICO POR HORA
# ==========================================

def consultar_hora(trafico, hora):

    if hora < 0 or hora > 23:
        print("Hora no válida.")
        return

    datos_hora = agrupar_por_hora(trafico)

    if hora not in datos_hora:
        print("No existen registros para esa hora.")
        return

    horas_pico, horas_no_pico, general = separar_horas(trafico)

    if hora in horas_pico:
        tipo = "Hora pico"
    else:
        tipo = "Hora no pico"

    print("\nINFORMACIÓN DEL TRÁFICO")
    print("Hora:", hora)
    print("Clasificación:", tipo)
    print("Velocidad promedio:",
          round(datos_hora[hora]["velocidad"], 2), "km/h")
    print("Flujo promedio:",
          round(datos_hora[hora]["flujo"], 2), "vehículos/hora")


# ==========================================
# 11. MOSTRAR ANÁLISIS DE ACCIDENTES
# ==========================================

def mostrar_accidentes(accidentes):

    resultados = accidentes_por_dia(accidentes)

    if len(resultados) == 0:
        print("No hay datos disponibles.")
        return

    print("\nANÁLISIS DE ACCIDENTES")

    mayor = resultados[0]

    for registro in resultados:

        print(registro[0], ":", round(registro[1], 2))

        if registro[1] > mayor[1]:
            mayor = registro

    print("\nDía con mayor promedio:", mayor[0])


# ==========================================
# 12. MOSTRAR ANÁLISIS DE VELOCIDAD
# ==========================================

def mostrar_velocidades(trafico):

    horas_pico, horas_no_pico, general = separar_horas(trafico)

    datos_hora = agrupar_por_hora(trafico)

    print("\nANÁLISIS DE VELOCIDAD")
    print("Velocidad promedio general:", round(general, 2), "km/h")

    print("\nHORAS PICO")

    for hora in horas_pico:
        print(hora, "hrs:",
              round(datos_hora[hora]["velocidad"], 2), "km/h")

    print("\nHORAS NO PICO")

    for hora in horas_no_pico:
        print(hora, "hrs:",
              round(datos_hora[hora]["velocidad"], 2), "km/h")

    print("\nVelocidad promedio no pico:",
          round(velocidad_no_pico(trafico), 2), "km/h")


# ==========================================
# 13. CONSULTAR INFORMACIÓN DE FLUJO
# ==========================================

def consultar_flujo(trafico):

    while True:

        print("""
ANÁLISIS DE FLUJO VEHICULAR

1. Consultar una velocidad específica.
2. Consultar el flujo dentro de un rango.
3. Regresar al menú principal.
""")

        try:
            opcion = int(input("Selecciona una opción: "))

        except ValueError:
            print("Ingresa una opción válida.")
            continue

        if opcion == 1:

            try:
                velocidad = float(input("Ingresa la velocidad en km/h: "))

                resultado = flujo_cercano(trafico, velocidad)

                if resultado is not None:

                    print("\nVelocidad registrada:", resultado[1], "km/h")
                    print("Flujo:", resultado[2], "vehículos/hora")

            except ValueError:
                print("Velocidad no válida.")

        elif opcion == 2:

            try:
                minimo = float(input("Velocidad mínima: "))
                maximo = float(input("Velocidad máxima: "))

                if minimo > maximo:
                    print("El mínimo no puede ser mayor al máximo.")
                    continue

                resultado = flujo_rango(trafico, minimo, maximo)

                print("Flujo promedio:",
                      round(resultado, 2), "vehículos/hora")

            except ValueError:
                print("Ingresa valores numéricos.")

        elif opcion == 3:
            break

        else:
            print("Opción no válida.")


# ==========================================
# 14. CONSULTAR UNA HORA
# ==========================================

def menu_hora(trafico):

    try:
        hora = int(input("Ingresa la hora que deseas consultar (0-23): "))

        consultar_hora(trafico, hora)

    except ValueError:
        print("Ingresa una hora válida.")


# ==========================================
# 15. MOSTRAR AGRUPACIÓN POR HORA
# ==========================================

def mostrar_agrupacion(trafico):

    resultados = agrupar_por_hora(trafico)

    print("\nRESUMEN DEL TRÁFICO POR HORA")

    for hora in sorted(resultados):

        print("\nHora:", hora)

        print("Velocidad promedio:",
              round(resultados[hora]["velocidad"], 2), "km/h")

        print("Flujo promedio:",
              round(resultados[hora]["flujo"], 2), "vehículos/hora")


# ==========================================
# 16. GENERAR REPORTE TXT
# ==========================================

def guardar_reporte(trafico, accidentes):

    resultados = accidentes_por_dia(accidentes)

    horas_pico, horas_no_pico, general = separar_horas(trafico)

    datos_hora = agrupar_por_hora(trafico)

    with open("reporte_trafico.txt", "w", encoding="utf-8") as archivo:

        archivo.write("SISTEMA DE ANÁLISIS DE TRÁFICO\n")
        archivo.write("TEAM 157\n\n")

        archivo.write("ANÁLISIS DE ACCIDENTES\n")

        for registro in resultados:

            archivo.write(
                registro[0] + ": " +
                str(round(registro[1], 2)) + "\n"
            )

        archivo.write("\nHORAS PICO\n")

        for hora in horas_pico:
            archivo.write(str(hora) + " hrs\n")

        archivo.write("\nHORAS NO PICO\n")

        for hora in horas_no_pico:
            archivo.write(str(hora) + " hrs\n")

        archivo.write("\nRESUMEN POR HORA\n")

        for hora in sorted(datos_hora):

            archivo.write(
                str(hora) + " hrs | Velocidad: " +
                str(round(datos_hora[hora]["velocidad"], 2)) +
                " km/h | Flujo: " +
                str(round(datos_hora[hora]["flujo"], 2)) +
                " vehículos/hora\n"
            )

        archivo.write("\nVELOCIDAD PROMEDIO NO PICO\n")
        archivo.write(str(round(velocidad_no_pico(trafico), 2)))

        archivo.write("\n\nFLUJO A 50 KM/H\n")
        archivo.write(str(round(flujo_rango(trafico, 50, 50), 2)))

        archivo.write("\n\nFLUJO PROMEDIO ENTRE 45 Y 55 KM/H\n")
        archivo.write(str(round(flujo_rango(trafico, 45, 55), 2)))

    print("Reporte guardado correctamente.")


# ==========================================
# 17. MENÚ PRINCIPAL
# ==========================================

def menu(trafico, accidentes):

    while True:

        print("""
========================================
       SISTEMA DE ANÁLISIS DE TRÁFICO
========================================

1. Análisis de accidentes.
2. Análisis de velocidad y horas pico.
3. Análisis de flujo vehicular.
4. Consulta del tráfico por hora.
5. Agrupación de registros por hora.
6. Generar y guardar reporte.
7. Salir.

========================================
""")

        try:
            opcion = int(input("Selecciona una opción: "))

        except ValueError:
            print("Ingresa una opción válida.")
            continue

        print("-" * 45)

        if opcion == 1:

            mostrar_accidentes(accidentes)

        elif opcion == 2:

            mostrar_velocidades(trafico)

        elif opcion == 3:

            consultar_flujo(trafico)

        elif opcion == 4:

            menu_hora(trafico)

        elif opcion == 5:

            mostrar_agrupacion(trafico)

        elif opcion == 6:

            guardar_reporte(trafico, accidentes)

        elif opcion == 7:

            print("Gracias por utilizar el sistema.")
            break

        else:

            print("Opción no válida.")


# ==========================================
# 18. FUNCIÓN PRINCIPAL
# ==========================================

def main():

    try:

        matriz = leer_archivo_csv()

        trafico, accidentes = convertir_matriz(matriz)

        # Procesamiento de datos
        promedios_accidentes = accidentes_por_dia(accidentes)

        agrupacion_horas = agrupar_por_hora(trafico)

        horas_pico, horas_no_pico, promedio_general = separar_horas(trafico)

        promedio_no_pico = velocidad_no_pico(trafico)

        flujo_50 = flujo_rango(trafico, 50, 50)

        flujo_45_55 = flujo_rango(trafico, 45, 55)

        # Iniciar menú
        menu(trafico, accidentes)

    except FileNotFoundError:

        print("No se encontró el archivo Datos.csv")

    except PermissionError:

        print("No se puede acceder al archivo.")


main()
