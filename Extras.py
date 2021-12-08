# BONUS TRACK #################################################################################
###############################################################################################

# UPSORT ######################################################################################
# UPSORT: Este metodo es mas intuitivo algoritmicamente pero es lento, se recomienda guardar las listas una vez ordenadas
# upSort(fechas, CeNO2, CoNO2, BoNO2, PaNO2) #metodo de ordenamiento
# Guardado y lectura de las listas
# guardar_listas(fechas, CeNO2, CoNO2, BoNO2, PaNO2)  # Guardado de las listas
# fechas, CeNO2, CoNO2, BoNO2, PaNO2 = leer_listas() # Lectura de las listas


def minPos(lista):
    """FUNCIÓN AUXILIAR de upSort, busca y devuelve la posición del minimo de una lista que le dés"""
    posMin = 0
    for i in range(len(lista)):
        if lista[i] < lista[posMin]:
            posMin = i
    return posMin


def upSort(fechas, a, b, c, d):
    """FUNCIÓN PRINCIPAL. Ordena la lista fechas, y en paralelo tambien cambia las respectivas
    posiciones en las otras listas. basado en el algoritmo de ordenamiento upSort"""
    for i in range(len(fechas)):
        if i % 50 == 0:
            print(i)
        posMin = i+minPos(fechas[i:])
        fechas[i], fechas[posMin] = fechas[posMin], fechas[i]
        a[i], a[posMin] = a[posMin], a[i]
        b[i], b[posMin] = b[posMin], b[i]
        c[i], c[posMin] = c[posMin], c[i]
        d[i], d[posMin] = d[posMin], d[i]
    return fechas, a, b, c, d

# Breakpoint Guardar y Leer #############################################################################

def guardar_listas(fechas, CeNO2, CoNO2, BoNO2, PaNO2):
    with open("listas/fechas.txt", "w") as archivo:
        for element in fechas:
            archivo.write(element.strftime("%Y, %m, %d, %H, %M") + "\n")
    with open("listas/CeNO2.txt", "w") as archivo:
        for element in CeNO2:
            archivo.write(str(element) + "\n")
    with open("listas/CoNO2.txt", "w") as archivo:
        for element in CoNO2:
            archivo.write(str(element) + "\n")
    with open("listas/BoNO2.txt", "w") as archivo:
        for element in BoNO2:
            archivo.write(str(element) + "\n")
    with open("listas/PaNO2.txt", "w") as archivo:
        for element in PaNO2:
            archivo.write(str(element) + "\n")

def leer_listas():
    fechas = []
    CeNO2 = []
    CoNO2 = []
    BoNO2 = []
    PaNO2 = []
    with open('listas/fechas.txt', 'r') as archivo:
        for line in archivo:
            linea = line[:-1]
            fechas.append(dt.datetime.strptime(linea, "%Y, %m, %d, %H, %M"))
    with open("listas/CeNO2.txt", "r") as archivo:
        for line in archivo:
            linea = line[:-1]
            CeNO2.append(float(linea))
    with open("listas/CoNO2.txt", "r") as archivo:
        for line in archivo:
            linea = line[:-1]
            CoNO2.append(float(linea))
    with open("listas/BoNO2.txt", "r") as archivo:
        for line in archivo:
            linea = line[:-1]
            BoNO2.append(float(linea))
    with open("listas/PaNO2.txt", "r") as archivo:
        for line in archivo:
            linea = line[:-1]
            PaNO2.append(float(linea))
    return fechas, CeNO2, CoNO2, BoNO2, PaNO2


#EXTRA GRÁFICOS##########################################################################################

def minPos(lista):
    """Antitesis de posMayor, recibe una lista y devuleve la posición del menor número entero de una lista de enteros.
    Función auxiliar de elSensorMasApagado."""
    posMin = 0
    for i in range(len(lista)):
        if lista[i] < lista[posMin]:
            posMin = i
    return posMin


def upSortpeq(fechas, a, b, c):
    """Ordenadora de listas"""
    for i in range(len(fechas)):
        posMin = i+minPos(fechas[i:])
        fechas[i], fechas[posMin] = fechas[posMin], fechas[i]
        a[i], a[posMin] = a[posMin], a[i]
        b[i], b[posMin] = b[posMin], b[i]
        c[i], c[posMin] = c[posMin], c[i]
    return fechas, a, b, c


def estadistica_gral(CeNO2, CoNO2, BoNO2, PaNO2):
    """ Estadistica general de las listas totales calcula un a lista de emision y cuenta los dias de emision"""
    competidores = ['LA BOCA', 'CENTENARIO', 'CORDOBA', 'PALERMO']

    contadores = [0, 0, 0, 0]
    prendido = [0, 0, 0, 0]
    for i in range(len(CeNO2)):
        if not np.isnan(CeNO2[i]):
            contadores[1] += CeNO2[i]
            prendido[1] += 1
        if not np.isnan(CoNO2[i]):
            contadores[2] += CoNO2[i]
            prendido[2] += 1
        if not np.isnan(BoNO2[i]):
            contadores[0] += BoNO2[i]
            prendido[0] += 1
        if not np.isnan(PaNO2[i]):
            contadores[3] += PaNO2[i]
            prendido[3] += 1

    emision = []
    for i in range(len(contadores)):
        if prendido[i] == 0:
            emision.append(0)
        else:
            emision.append(contadores[i]/prendido[i])
    return emision, competidores


def mapa_toxico(CeNO2, CoNO2, BoNO2, PaNO2):
    """Genera un mapa dependiendo de la toxicidad de cada estacion asigna distintos iconos y el radio es el promedio de emision"""
    coordenadas, nombre_estacion, promx, promy = cargo_datos_estaciones(
        'estaciones-ambientales.csv')
    colores = ['red', 'blue', 'green', 'purple']
    zeros, competidores = estadistica_gral(CeNO2, CoNO2, BoNO2, PaNO2)
    upSortpeq(zeros, competidores, coordenadas, colores)

    iconos = ["fa-question-circle-o", "recycle",
              "bomb", "glyphicon-fire"]
    m = folium.Map(location=[promy, promx], zoom_start=12.5)
    for j in range(len(zeros)):
        if j == 3:
            folium.Marker(coordenadas[j],
                          # popup=f"<i>Estacion {nombre_estacion[i]}</i>",
                          tooltip=f"Estacion {competidores[j]}",
                          icon=folium.Icon(color=colores[j], icon=iconos[j])).add_to(m)
        else:
            folium.Marker(coordenadas[j],
                          # popup=f"<i>Estacion {nombre_estacion[i]}</i>",
                          tooltip=f"Estacion {competidores[j]}",
                          icon=folium.Icon(color=colores[j], icon=iconos[j], prefix="fa")).add_to(m)
        folium.Circle(
            radius=zeros[j]*50,
            location=coordenadas[j],
            tooltip=f"Emision de NO2 promedio",
            color=colores[j],
            fill=True,
        ).add_to(m)
    return m


# ? 07 Mapa Folium Version 2.0


def mapa_longitudinal():
    """
    Funcion que crea mapas para las estaciones a lo largo del tiempo. 
    """
    # Lectura del archivo estaciones para generar listas
    coordenadas, nombre_estacion, promx, promy = cargo_datos_estaciones(
        'estaciones-ambientales.csv')

    # Se crean los ratios
    ratios_heat = crearListasDeRatios(
        fechasInicio, CeMeansem, CoMeansem, BoMeansem, PaMeansem, 0.8)

    # Se crean las coordenadas iniciales
    initial_data = coordenadas

    # Se crean los datos para todas las semanas
    move_data = np.random.normal(size=(4, 2)) * 0
    data = [(initial_data + move_data * i).tolist()
            for i in range(len(fechasInicio))]

    # Se agregan los datos de los ratios creados
    for i in range(len(data)):
        for e in range(len(data[i])):
            data[i][e].append([ratios_heat[nombre_estacion[e]][i]])
    dias = []

    for e in fechasInicio:  # Creamos los labels
        dias.append(datetime.strftime(e, "%Y-%m-%d"))
    # Se grafica
    m = folium.Map([promy, promx], tiles="CartoDB Dark_Matter", zoom_start=13)
    hm = plugins.HeatMapWithTime(data, gradient={
        0.0: 'blue', 0.2: 'lime', 0.4: 'yellow', 0.6: 'orange', 0.8: 'red'}, min_opacity=0.4, max_opacity=2, radius=50, index=dias)
    hm.add_to(m)
    return m
