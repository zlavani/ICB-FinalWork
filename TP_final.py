# %%
#GENERAL
import csv
import datetime as dt
from datetime import datetime, timedelta

#FOLLIUM
import folium  # Libreria para mapas
from folium import plugins  # Distintos graficos de Folium

#MATPLOTLIB
import matplotlib.pyplot as plt  # Libreria para graficos
from matplotlib import ticker
from matplotlib.ticker import MaxNLocator  # Permite arreglar ejes
import matplotlib.dates as mdates  # Transforma fechas en graficos
from scipy.signal import savgol_filter  # Permite hacer ajuste a graficos

# 01 FECHAS #############################################################################


def crearListasCrudasDeFechasYHoras(archivoCsv):
    """FUNCIÓN AUXILIAR: A partir del archivo csv pasado genera dos listas a partir de la columna con las fechas 
    y otra con las horas"""
    with open(archivoCsv, "rt") as archivo:
        filas = csv.reader(archivo)
        next(filas)
        fechasStr = []
        horasInt = []
        for i in filas:
            fechasStr.append(i[0][:2]+i[0][2:5]+i[0][5:9])
            horasInt.append(int(i[1]))
    return fechasStr, horasInt


def pasarFechasAFormatoDatetime(lista):
    """FUNCIÓN AUXILIAR: Esta funcioon transforma la lista pasada con fechas a un formato Datetime"""
    fechasDatetime = []
    for i in lista:
        fechasDatetime.append(dt.datetime.strptime(i, "%d%b%Y"))
    return fechasDatetime


def sacarDiasDeHorasMayoresA24(listaHorasInt):
    """FUNCIÓN AUXILIAR: A partir de una lista de horas la descompone en sumar un dia y pasar el resto de horas en otra lista"""
    horas = []
    dias = []
    for i in listaHorasInt:
        if i >= 24:
            horas.append(i % 24)
            dias.append(i//24)
        else:
            horas.append(i)
            dias.append(0)
    return horas, dias


def convertir_fechas(archivoCsv):
    """FUNCIÓN PRINCIPAL: que lee el csv y a partir del mismo lo que hace es generar una lista de fechas"""
    fechasStr, horasInt = crearListasCrudasDeFechasYHoras(archivoCsv)
    fechasDatetime = pasarFechasAFormatoDatetime(fechasStr)
    horas, dias = sacarDiasDeHorasMayoresA24(horasInt)
    fechas = []
    for i in range(len(fechasDatetime)):
        fechas.append(fechasDatetime[i] + dt.timedelta(days=dias[i], hours=horas[i]))
    return fechas

# 02 NO2 #############################################################################


def crearListasStrNO2(archivoCsv):
    """FUNCIÓN AUXILIAR: Recibe un archivo .csv, y devuelve la mediciones de NO2 (para cada sensor) aún como string"""
    with open(archivoCsv, "rt") as archivoCsv:
        filas = csv.reader(archivoCsv)
        next(filas)
        NO2CeStr, NO2CoStr, NO2BoStr, NO2PaStr = [], [], [], []
        for i in filas:
            NO2CeStr.append(i[3])
            NO2CoStr.append(i[6])
            NO2BoStr.append(i[9])
            NO2PaStr.append(i[12])
    return NO2CeStr, NO2CoStr, NO2BoStr, NO2PaStr


def procesarListasStrNO2(lista):
    """FUNCIÓN AUXILIAR: Recibe un lista de strings y devuelve una lista de enteros (y "NaN"s)"""
    listaInt = []
    for i in lista:
        try:
            if i == "<0.05":
                listaInt.append(0.025)
            else:
                listaInt.append(int(i))
        except:
            listaInt.append("NaN")
    return listaInt


def crearListasNO2(archivocsv):
    """FUNCIÓN PRINCIPAL: recibe un archivo csv y devuelve las listas de las mediciones de NO2 por cada estación"""
    NO2CeStr, NO2CoStr, NO2BoStr, NO2PaStr = crearListasStrNO2(archivocsv)
    CeNO2 = procesarListasStrNO2(NO2CeStr)
    CoNO2 = procesarListasStrNO2(NO2CoStr)
    BoNO2 = procesarListasStrNO2(NO2BoStr)
    PaNO2 = procesarListasStrNO2(NO2PaStr)
    return CeNO2, CoNO2, BoNO2, PaNO2


# 03 ORDENAMIENTO #############################################################################

def moverMayoresYMenores(lista, a, b, c, d, inicio, fin):
    """FUNCIÓN AUXILIAR: Acomoda los elementos de las listas a,b,c y d, en función del
    ordenamiento (creciente) de la lista 'lista'. El reordenamiento de los elementos se realiza
    según sean mayores o menores a un pivote (como indica el algoritmode quickSort).
    Reordena, devuelve la posición donde se encuentra (y le corresponde) al pivote."""
    pivote = lista[inicio]
    punIz = inicio+1
    punDe = fin
    while punIz <= punDe:
        while punIz <= punDe and lista[punIz] <= pivote:
            punIz += 1
        while lista[punDe] > pivote:
            punDe -= 1
        if punIz < punDe:
            lista[punIz], lista[punDe] = lista[punDe], lista[punIz]
            a[punIz], a[punDe] = a[punDe], a[punIz]
            b[punIz], b[punDe] = b[punDe], b[punIz]
            c[punIz], c[punDe] = c[punDe], c[punIz]
            d[punIz], d[punDe] = d[punDe], d[punIz]
    lista[inicio], lista[punDe] = lista[punDe], lista[inicio]
    a[inicio], a[punDe] = a[punDe], a[inicio]
    b[inicio], b[punDe] = b[punDe], b[inicio]
    c[inicio], c[punDe] = c[punDe], c[inicio]
    d[inicio], d[punDe] = d[punDe], d[inicio]
    return punDe


def quickSortAux(lista, a, b, c, d, inicio, fin):
    """FUNCIÓN AUXILIAR de quickSort, recibe cinco listas y las posiciones (inicio y fin)
    entre los cuales se encuentran los elemento que se desean ordenar."""
    if inicio < fin:
        posPivote = moverMayoresYMenores(lista, a, b, c, d, inicio, fin)
        quickSortAux(lista, a, b, c, d, inicio, posPivote-1)
        quickSortAux(lista, a, b, c, d, posPivote+1, fin)


def quickSort(lista, a, b, c, d):
    """FUNCIÓN PRINCIPAL: Recibe sólo las cinco listas, y indica los parámetros necesarios
    para que función quickSortAux pueda funcionar correctamente"""
    quickSortAux(lista, a, b, c, d, 0, len(lista)-1)
    return print("Quicksort finalizado!")

# 04 SEMANAS #############################################################################


def buscarPrimeryUltimoLunes(Fechas):
    """FUNCIÓN AUXILIAR: recibe una lista de fechas (ordenadas) en formato datetime, busca
    y devuelve el primer y último lunes en ese rango de fechas"""
    i = 0
    j = len(Fechas)-1
    while dt.datetime.strftime(Fechas[i], "%A") != "Monday":
        i += 1
    while dt.datetime.strftime(Fechas[j], "%A") != "Sunday":
        j -= 1
    primerLunes = Fechas[i].replace(hour=0, minute=0, second=0)
    ultimoLunes = (Fechas[j]+dt.timedelta(days=1)
                   ).replace(hour=0, minute=0, second=0)
    return primerLunes, ultimoLunes


def crearListaDeLunes(primerLunes, ultimoLunes):
    """FUNCIÓN AUXILIAR: Recibe en formato datetime un lunes inicial, y un  lunes final,
    y crea una lista con todos los lunes (en formato datetime) entre esos dos parámetros de entrada"""
    listaDeLunes = []
    i = primerLunes
    while i <= ultimoLunes:
        listaDeLunes.append(i)
        i += dt.timedelta(days=7)
    return listaDeLunes


def crearListaDeListas(listaLunes):
    """FUNCIÓN AUXILIAR: Sabiendo/recibiendo la lista de n cantidad de lunes, crea una
    lista n-1 cantidad de listas vacias."""
    listaDeListas = []
    for i in range(len(listaLunes)-1):
        listaDeListas.append([])
    return listaDeListas


def extraer_semanas(fechas):
    """FUNCIÓN PRINCIPAL: Dada una lista de fechas (ordenadas), separa los indices de las fechas en listas por cada
    semana completa (de un lunes 00:00:00hs al próximo lunes 00:00:00hs)"""
    primerLunes, ultimoLunes = buscarPrimeryUltimoLunes(fechas)
    bolsaLunes = crearListaDeLunes(primerLunes, ultimoLunes)
    bolsaListas = crearListaDeListas(bolsaLunes)
    i, j, k = 0, 0, 0
    while fechas[i] < bolsaLunes[j]:
        i += 1
    while j < len(bolsaLunes) and k < len(bolsaListas):
        while fechas[i] >= bolsaLunes[j] and fechas[i] < bolsaLunes[j+1]:
            bolsaListas[k].append(i)
            i += 1
        j += 1
        k += 1
    return bolsaListas

# 05 PROMEDIOS SEMANALES #############################################################################


def calcularPromediosSemanales(listaDeSemanas, listaDeNO2):
    """FUNCIÓN AUXILIAR:Recibe una lista de índices agrupados por semanas, y la lista de mediciones de
    NO2 para un dado sensor, y crea (para ese sensor) una lista de promedios semanales"""
    listaPromedios = []
    for semana in listaDeSemanas:
        if len(semana) == 0:
            listaPromedios.append(0)
        else:
            suma = 0
            denominador = 0
            for i in semana:
                if listaDeNO2[i] != "NaN":
                    suma += listaDeNO2[i]
                    denominador += 1
            if denominador == 0:
                listaPromedios.append(0)
            else:
                listaPromedios.append(suma/denominador)
    return listaPromedios


def obtener_promedio(fechas, listaDeSemanas, CeNO2, CoNO2, BoNO2, PaNO2):
    """FUNCIÓN PRINCIPAL: recibe una lista de fechas, una lista con los indices separados por semanas,
    y las listas mediciones de NO2 para cada una de las estaciones (CeNO2, CoNO2, BoNO2, PaNO2)"""
    start, end = buscarPrimeryUltimoLunes(fechas)
    fechasInicio = (crearListaDeLunes(start, end))[:-1]
    aMean = calcularPromediosSemanales(listaDeSemanas, CeNO2)
    bMean = calcularPromediosSemanales(listaDeSemanas, CoNO2)
    cMean = calcularPromediosSemanales(listaDeSemanas, BoNO2)
    dMean = calcularPromediosSemanales(listaDeSemanas, PaNO2)
    return fechasInicio, aMean, bMean, cMean, dMean

# 07 MAPAS SEMANALES #############################################################################

# PROMEDIOS ANUALES


def buscarIndicesDeCadaAño(listaFechas, anio, inicio):
    """FUNCIÓN AUXILIAR: Recibe una lista de fechas ordenada, una año de busqueda y un índice
    de inicio de la iteración, y devuelve una lista de indices"""
    indices = []
    i = inicio
    while True:         # Recorremos la listaFechas buscando coincidencias con nuestro anio para guardar los indices
        if i == len(listaFechas):
            return indices
        elif dt.datetime.strftime(listaFechas[i], "%Y") != f"{anio}":
            return indices
        elif dt.datetime.strftime(listaFechas[i], "%Y") == f"{anio}":
            indices.append(i)
            i += 1


def crearListaIndicesDeAños(fechas, inicio, fin):
    """FUNCIÓN AUXILIAR: Recibe una lista de fechas, un año de inicio, y uno de fin, y devuelve una lista
    donde para cada anio tiene una lista, que contiene los indices incial y final de cada anio en la lista de fechas"""
    anios = list(range(int(inicio), int(
        fin)+1))      # Generamos una lista de anios y luego guardamos las posiciones (inicial y final) de los mismos en lista_anios_completa
    lista_anios_completa = []
    arranque = 0
    for anio in anios:
        indices = buscarIndicesDeCadaAño(fechas, anio, arranque)
        if len(indices) > 0:
            lista_anios_completa.append([indices[0], indices[-1]])
            arranque = indices[-1]+1
        else:
            lista_anios_completa.append([0, 0])
    return anios, lista_anios_completa


def crearListasPromediosAnuales(CeNO2, CoNO2, BoNO2, PaNO2, anios):
    """FUNCIÓN AUXILIAR: Genera un promedio de todos las emisiones del gas para los indices dados para cada anio"""
    ListasPromediosAnuales = []
    for anio in anios:    # Para cada anio calcula un promedio de todas las estaciones
        num = 0
        den = 0
        for i in range(anio[0], anio[1]):
            if CeNO2[i]!="NaN":
                num += CeNO2[i]
                den += 1
            if CoNO2[i]!="NaN":
                num += CoNO2[i]
                den += 1
            if BoNO2[i]!="NaN":
                num += BoNO2[i]
                den += 1
            if PaNO2[i]!="NaN":
                num += PaNO2[i]
                den += 1
        ListasPromediosAnuales.append(num/den)
    return ListasPromediosAnuales


def obtener_promedio_anual(CeNO2, CoNO2, BoNO2, PaNO2):
    """FUNCIÓN PRINCIPAL: Para cada anio entre inicio y fin calcula el promedio de emision del NO2
    y lo devuelve en formato lista"""
    inicio = dt.datetime.strftime(fechas[0], "%Y")
    fin = dt.datetime.strftime(fechas[-1], "%Y")
    anios, indices_anios = crearListaIndicesDeAños(fechas, inicio, fin)# Lista con posiciones de los anios inicial y final
    mean_anual = crearListasPromediosAnuales(CeNO2, CoNO2, BoNO2, PaNO2, indices_anios)  # Promedio anual
    return mean_anual

# RATIOS DE EMISIÓN #


def crearListasDeRatios(fechasInicio, CeMeansem, CoMeansem, BoMeansem, PaMeansem, factor):
    """Para la emision promedio semanal, genera el ratio de emision semanal relativizado al promedio anual. 
    Recibe la listas de promedios anuales y semanales, y ademas la lista de fechas inicio para poder 
    relacionar una lista con la otra.
    Devuelve un diccionario con los nombres de las estaciones como keys y como values la lista de los ratios"""
    promedio_anual = obtener_promedio_anual(CeNO2, CoNO2, BoNO2, PaNO2)                  # Se calcula el promedio anual para poder relativizar
    anios = list(range(int(dt.datetime.strftime(fechas[0], "%Y")), int(dt.datetime.strftime(fechas[-1], "%Y"))+1))                  # Generacion de las listas de anios
    CeRadios, CoRadios, BoRadios, PaRadios = [], [], [], []# Para cada estacion se recorre el promedio semanal y se lo relativiza al anio correspondiente
    for i in range(len(fechasInicio)):
        for j in range(len(anios)):
            if int(dt.datetime.strftime(fechasInicio[i], "%Y")) == anios[j]:
                CeRadios.append((CeMeansem[i]/promedio_anual[j])*factor)
                CoRadios.append((CoMeansem[i]/promedio_anual[j])*factor)
                BoRadios.append((BoMeansem[i]/promedio_anual[j])*factor)
                PaRadios.append((PaMeansem[i]/promedio_anual[j])*factor)
    ratios = {'LA BOCA': BoRadios, 'CENTENARIO': CeRadios,
              'CORDOBA': CoRadios, 'PALERMO': PaRadios}                       # Generacion de un diccionario para retornar

    return ratios

# ARCHIVOS ESTACIONES ##


def cargo_datos_estaciones(archivocsv):
    """A partir del archivo de las estaciones genera distintas listas de utilidad para los mapas"""
    coordenadas = []
    valoresx = []
    valoresy = []
    nombre_estacion = []
    # Lectura del archivo y se guardan los valores de interes en distintas listas
    with open(archivocsv, 'r', encoding="utf8") as archivo:
        filas = csv.reader(archivo, delimiter=';')
        next(filas)
        for line in filas:
            coordenadas.append(
                [float(line[1].replace(',', '.')), float(line[0].replace(',', '.'))])
            valoresx.append(float(line[0].replace(',', '.')))
            valoresy.append(float(line[1].replace(',', '.')))
            nombre_estacion.append(line[2])
    promx = sum(valoresx) / len(valoresx)
    promy = sum(valoresy) / len(valoresy)
    return coordenadas, nombre_estacion, promx, promy


def calculo_fecha_desde_semanas(delta):
    """
    A partir del dato de semanas en la funcion de mapa, calcula la fecha aproximada de la misma
    Calcula a partir del '2009-10-04'
    """
    if isinstance(delta, int):
        fecha = '2009-10-04'
        fecha = datetime.strptime(fecha, "%Y-%m-%d")
        delta = int(delta)
        final = fecha + timedelta(weeks=delta)
        return (final.date())
    elif isinstance(delta, str):
        try:
            fecha = '2009-10-04'
            d0 = dt.datetime.strptime(fecha, "%Y-%m-%d")
            d1 = dt.datetime.strptime(delta, "%Y-%m-%d")
            delta = d1 - d0
            dif = (delta.days)//7
            return dif
        except ValueError:
            print('Format is YYYY-MM-DD')


# FUNCIÓN PRINCIPAL - crear mapas

def crearMapasSemanales(fecha, RutaGuardado, crearTodosLosMapas=False):
    """
    Funcion que crea mapas para las estaciones.
    Permite con el parametro todas, generar la totalidad de las fotos de mapas semana a semana
    Ademas permite ingresar una determinada semana/fecha y generar un mapa para la misma
    """
    coordenadas, nombre_estacion, promx, promy = cargo_datos_estaciones('estaciones-ambientales.csv')  # Lectura del archivo estaciones para generar listas
    ratios = crearListasDeRatios(
        fechasInicio, CeMeansem, CoMeansem, BoMeansem, PaMeansem, 1000)  #Creamos los ratios para el mapa semanal
    colores = ['red', 'blue', 'green', 'purple']
    if crearTodosLosMapas == True:  # Decision de si recorremos todas las semanas o una en particular
        fecha_final = len(fechasInicio)
        fecha_inicial = 0
    elif crearTodosLosMapas == False:
        if isinstance(fecha, str):
            fecha = calculo_fecha_desde_semanas(fecha)
        fecha_final = fecha+1
        fecha_inicial = fecha
    for j in range(fecha_inicial, fecha_final):  # Generamos el mapa requerido o los mapas
        m = folium.Map(location=[promy, promx], zoom_start=12.5)
        fecha = calculo_fecha_desde_semanas(j)
        for i in range(len(coordenadas)):  # Graficamos las estaciones
            if ratios[nombre_estacion[i]][j]!="NaN":
                folium.Marker(coordenadas[i],
                              tooltip=f"Estacion {nombre_estacion[i]}",
                              icon=folium.Icon(color=colores[i], icon="info-sign")).add_to(m)
                folium.Circle(
                    radius=ratios[nombre_estacion[i]][j],
                    location=coordenadas[i],
                    tooltip=f"Emision de NO2 en la semana del {fecha}",
                    color=colores[i],
                    fill=True,
                ).add_to(m)
            if ratios[nombre_estacion[i]][j] == 0:
                folium.Marker(coordenadas[i],
                              tooltip=f"Estacion {nombre_estacion[i]}",
                              icon=folium.Icon(color='gray',
                                               icon="glyphicon glyphicon-remove", angle=180)).add_to(m)
                folium.CircleMarker(
                    location=coordenadas[i],
                    radius=5, popup="NaN",
                    tooltip=f"N/A semana {fecha}",
                    color="black", fill=True, fill_color="#3186cc").add_to(m)
            m.save(f"{RutaGuardado}/mapa_" + str(fecha)+".html")    # El usuario debe elegir la ruta
    return m, print ("Mapa/s generado/s!")


# 08  MATPLOTLIB #########################################################################

# PLOT #######

def crearGraficoPlot(fechasInicio, CeMean, CoMean, BoMean, PaMean, suavizado=False):
    """plotea los promedios semanales (CeMean,CoMean,BoMean,PaMean), en función
    del tiempo (fechas de inicio). Con el parametro suavizado genera un ajuste para
    que no tenga forma de pico el grafico y sea mas suave los cambios mediante un ajuste. """
    fig, ax = plt.subplots(figsize=(12, 6))
    plt.xticks(rotation=45)
    ax.margins(x=0.02)
    ax.set_title(f'Promedio Semanal de Emision de NO2',
                 fontdict={'fontsize': 18, 'fontweight': 'bold'})
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y %b'))
    ax.xaxis.set_major_locator(MaxNLocator(nbins=30))
    if suavizado == False:
        plt.plot(fechasInicio, CeMean, "g", label="Centenario")
        plt.plot(fechasInicio, CoMean, "r", label="Córdoba")
        plt.plot(fechasInicio, BoMean, "b", label="La Boca")
        plt.plot(fechasInicio, PaMean, "y", label="Palermo")
    elif suavizado == True:
        plt.plot(fechasInicio, savgol_filter(
            CeMean, 51, 3), "green", label="Centenario")  # window size 51, polynomial order 3
        plt.plot(fechasInicio, savgol_filter(
            CoMean, 51, 3), "r", label="Córdoba")
        plt.plot(fechasInicio, savgol_filter(
            BoMean, 51, 3), "b", label="La Boca")
        plt.plot(fechasInicio, savgol_filter(
            PaMean, 51, 3), "y", label="Palermo")
    plt.ylim(-1, 90)
    plt.legend(loc="best")
    ax.set_xlabel('Time (weeks)', fontdict={
                  'fontsize': 14, 'fontweight': 'bold'})
    ax.set_ylabel("NO2 Mean",
                  fontdict={'fontsize': 14, 'fontweight': 'bold'})
    plt.show()
    return print("ok! Gráfico creados!")


# SCATTER ########

def crearGraficoScatter(fechasInicio, CeMean, CoMean, BoMean, PaMean):
    """
    Plotea de manera las emisiones pasadas, en función del tiempo.
    """
    fig, ax = plt.subplots(figsize=(12, 6))
    plt.xticks(rotation=45)
    ax.margins(x=0.02)
    ax.set_title(f'Promedio Semanal de Emision de NO2',
                 fontdict={'fontsize': 18, 'fontweight': 'bold'})
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y %b'))
    ax.xaxis.set_major_locator(MaxNLocator(nbins=30))
    plt.ylim(-1, 90)
    plt.legend(loc="best")
    ax.set_xlabel('Time (weeks)', fontdict={
                  'fontsize': 14, 'fontweight': 'bold'})
    ax.set_ylabel("NO2 Mean",
                  fontdict={'fontsize': 14, 'fontweight': 'bold'})
    plt.scatter(fechasInicio, CeMean, s=2, c="g", alpha=1, label="Centenario")
    plt.scatter(fechasInicio, CoMean, s=2, c="r", alpha=1, label="Córdoba")
    plt.scatter(fechasInicio, BoMean, s=2, c="b", alpha=1, label="La Boca")
    plt.scatter(fechasInicio, PaMean, s=2, c="y", alpha=1, label="Palermo")
    plt.legend(loc="best")
    plt.show()
    return print("ok! Gráfico creado!")


# SUBPLOTS ###

def procesarListasStrNO2Ceros(lista):
    """Para la lista pasada transforma los valores a int, ó a ceros"""
    listaInt = []
    for i in lista:
        try:
            if i == "<0.05":
                listaInt.append(0.025)
            else:
                listaInt.append(int(i))
        except:
            listaInt.append(0)
    return listaInt


def crearListasNO2Ceros(archivocsv):
    """ Similar a crear lista de gas pero con nueva transformacion de las listas de las estaciones"""
    centenarioNoInt, cordobaNoInt, bocaNoInt, palermoNoInt = crearListasStrNO2(
        archivocsv)
    centenarioNO2 = procesarListasStrNO2Ceros(centenarioNoInt)
    cordobaNO2 = procesarListasStrNO2Ceros(cordobaNoInt)
    bocaNO2 = procesarListasStrNO2Ceros(bocaNoInt)
    palermoNO2 = procesarListasStrNO2Ceros(palermoNoInt)
    return centenarioNO2, cordobaNO2, bocaNO2, palermoNO2


def crearGraficoMedicionesDirectas(archivocsv):
    """Funcion que genera distintos subplots para cada estacion, graficando la emision de NO2 (sin promedios semanales)
    en funcion del tiempo."""
    fechas = convertir_fechas(archivocsv)
    CeNO2_ceros, CoNO2_ceros, BoNO2_ceros, PaNO2_ceros = crearListasNO2Ceros(
        archivocsv)
    quickSort(fechas, CeNO2_ceros, CoNO2_ceros, BoNO2_ceros, PaNO2_ceros)
    estacion = [CeNO2_ceros, CoNO2_ceros,
                BoNO2_ceros, PaNO2_ceros]
    nombre_estacion = ['CENTENARIO', 'CORDOBA', 'LA BOCA', 'PALERMO']
    colores = ['g', 'r', 'b', 'y']
    nrow = 4
    ncol = 1
    fig, axes = plt.subplots(nrow, ncol, sharex='col',
                             sharey=True, figsize=(16, 15))
    count = 0
    for i in axes:
        i.margins(x=0)
        i.scatter(fechas, estacion[count], color=colores[count], s=1)
        plt.xticks(rotation=45)
        i.set_ylabel("NO2 Mean",
                     fontdict={'fontsize': 14, 'fontweight': 'bold'})
        plt.ylim(-1, 200)
        i.set_title(f'{nombre_estacion[count]}')
        i.xaxis.set_major_locator(MaxNLocator(nbins=35))
        for tick in i.xaxis.get_major_ticks():
            tick.label.set_rotation(45)
            tick.label.set_fontsize(7)
            tick.label.set_fontsize('medium')
        count += 1
    plt.setp(axes[-1], xlabel='Fecha')
    plt.xlabel("Fecha",
               fontdict={'fontsize': 14, 'fontweight': 'bold'})
    plt.suptitle(
        "Emision de NO2 a lo largo de los años en las distintas estaciones", fontsize=20, fontweight='bold')


    plt.show()

#09 SENSOR APAGADO#####################################################################


def posMayor(lista):
    """FUNCIÓN AUXILIAR: Recibe una lista y devuleve la posición del número entero deuna lista de enteros.Función auxiliar
    de elSensorMasApagado."""
    i = 1
    mayor = 0
    while i < len(lista):
        if lista[mayor] < lista[i]:
            mayor = i
            i += 1
        else:
            i += 1
    return mayor


def elSensorMasApagado(CeNO2, CoNO2, BoNO2):
    """FUNCIÓN PRINCIPAL: recibe tres lista de mediciones de NO2, cuenta la cantidad medición en la que
    el sensor estuvo apagado ("NaN"), devuelve un string indicando el nombre del
    sensor que estuvo más tiempo apagado"""
    competidores = ["Centenario", "Córdoba", "La Boca"]
    contadores = [0, 0, 0]
    for i in range(len(CeNO2)):
        if CeNO2[i] == "NaN":
            contadores[0] += 1
        if CoNO2[i] == "NaN":
            contadores[1] += 1
        if BoNO2[i] == "NaN":
            contadores[2] += 1
    j = posMayor(contadores)
    return competidores[j]


# GENERACIÓN DE PARÁMETROS NECESARIOS PARA LAS CORRIDAS Y PLOTS############################################
archivoEstaciones = "estaciones-ambientales.csv"
archivocsv = "calidad-aire.csv"  # Ubicacion de los archivos en carpeta del programa


def crearParámetrosNecesarios(archivocsv):
    # 01 Fechas. Convertimos las fechas y creamos la lista de la misma desde el archivo csv
    fechas = convertir_fechas(archivocsv)
    # 02 NO2. Generamos las listas de emision de cada estacion a partir del archivocsv
    CeNO2, CoNO2, BoNO2, PaNO2 = crearListasNO2(archivocsv)
    # 03 Ordenamiento de las listas - QUICKSORT
    quickSort(fechas, CeNO2, CoNO2, BoNO2, PaNO2)
    # 04 Semanas. Generacion de las listas de indices de los dias de cada semana
    listaDeSemanas = extraer_semanas(fechas)
    fechasInicio, CeMeansem, CoMeansem, BoMeansem, PaMeansem = obtener_promedio(fechas, listaDeSemanas, CeNO2, CoNO2, BoNO2, PaNO2)  # 06 Promedio Semanal
    return fechas, CeNO2, CoNO2, BoNO2, PaNO2, fechasInicio, CeMeansem, CoMeansem, BoMeansem, PaMeansem


fechas, CeNO2, CoNO2, BoNO2, PaNO2, fechasInicio, CeMeansem, CoMeansem, BoMeansem, PaMeansem = crearParámetrosNecesarios(
    archivocsv)
print("Listas y parámetros generados!")


# GRAFICOS ####################################################################################################

# MAPAS SEMANALES
# Crea todos los mapas semanales (crearTodosLosMapas=True, e ignore/a la fecha introducida)
# Crear mapa para una semana específica (crearTodosLosMapas=False, e indicar la fecha en "YYYY-MM-DD").
# PRECAUCIÓN: Crear una carpeta 'CarpetaMapas', antes de ejecutar está función.
crearMapasSemanales("2020-03-15",'CarpetaMapas', crearTodosLosMapas=False)


# GRAFICO PLOT Y SCATTER DE EMISION
crearGraficoPlot(fechasInicio, CeMeansem, CoMeansem, BoMeansem, PaMeansem, suavizado=False)
crearGraficoScatter(fechasInicio, CeMeansem, CoMeansem, BoMeansem, PaMeansem)

# EL SENSOR MÁS APAGADO
print("El sensor más apagado fue el de Palermo, el segundo el de", elSensorMasApagado(CeNO2, CoNO2, BoNO2),", como puede obervarse en una figura siguiente.")
crearGraficoMedicionesDirectas(archivocsv)


# %% EXTRAS/BONUSTRACK #############################################################################################
import numpy as np
from Extras import mapa_promedios_totales_estacion, crearGraficoScatter_pyexpress

# Mapa Folium A lo largo del tiempo
def mapas_semanales_evolucion(fechasInicio, CeMeansem, CoMeansem, BoMeansem, PaMeansem):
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


# INTERACTIVE-MOVIE.
# Evolucion de las emisiones semanales de NO2 a lo largo del tiempo.
#mapas_semanales_evolucion(fechasInicio,  CeMeansem, CoMeansem, BoMeansem, PaMeansem)

# MAPA PROMEDIOS TOTALES.
# De emision de NO2 para cada estacion, en el rango de los años en cuestión (2009-2021).
#mapa_promedios_totales_estacion(CeNO2, CoNO2, BoNO2, PaNO2)




# SCATTER PYEXP.
# Grafico Scatter Pyexp: Promedios Emisiones semanales.
#crearGraficoScatter_pyexpress(fechasInicio,  CeMeansem, CoMeansem, BoMeansem, PaMeansem)  # Semanales

# %%
