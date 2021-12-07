import csv
import datetime as dt
import numpy as np
import folium
import matplotlib.pyplot as plt

# 01 FECHAS #############################################################################

def crearListasCrudasDeFechasYHoras(archivoCsv):
    """A partir del archivo csv pasado genera dos listas a partir de la columna con las fechas 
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
    """
    Esta función transforma la lista pasada con fechas a un formato Datetime
    """
    fechasDatetime = []
    for i in lista:
        fechasDatetime.append(dt.datetime.strptime(i, "%d%b%Y"))
    return fechasDatetime

def sacarDiasDeHorasMayoresA24(listaHorasInt):
    """
    A partir de una lista de horas la descompone en sumar un dia y pasar el resto de horas en otra lista 
    """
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
        fechas.append(fechasDatetime[i] +
                      dt.timedelta(days=dias[i], hours=horas[i]))
    return fechas

# 02 NO2 #############################################################################

def crearListasStrNO2(archivoCsv):
    """Recibe un archivo .csv, y devuelve la mediciones de NO2 aún como string"""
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
    """Recibe un lista de strings y devuelve una lista de enteros (y "NaN"s)"""
    listaInt = []
    for i in lista:
        try:
            if i == "<0.05":
                listaInt.append(0.025)
            else:
                listaInt.append(int(i))
        except:
            listaInt.append(np.nan)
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
    """función auxiliar de quickSort, recibe cinco listas y las posiciones (inici y fin)
    entre los cuales se encuentran los elemento que se desean ordenar."""
    if inicio < fin:
        posPivote = moverMayoresYMenores(lista, a, b, c, d, inicio, fin)
        quickSortAux(lista, a, b, c, d, inicio, posPivote-1)
        quickSortAux(lista, a, b, c, d, posPivote+1, fin)

def quickSort(lista, a, b, c, d):
    """Recibe sólo las cinco listas, y indica los parámetros necesarios para que función
    quickSortAux pueda funcionar correctamente"""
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
    ultimoLunes = (Fechas[j]+dt.timedelta(days=1)).replace(hour=0, minute=0, second=0)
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
    """FUNCIÓN AUXILIAR: Dada una lista de fechas (ordenadas), separa los indices de las fechas en listas por cada
    semana completa (de un lunes 00:00:00hs al próximo lunes 00:00:00hs)"""
    primerLunes, ultimoLunes = buscarPrimeryUltimoLunes(fechas)
    bolsaLunes = crearListaDeLunes(primerLunes, ultimoLunes)
    bolsaListas = crearListaDeListas(bolsaLunes)
    i,j,k=0,0,0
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
    """"""
    listaPromedios = []
    for semana in listaDeSemanas:
        if len(semana) == 0:
            listaPromedios.append(0)
        else:
            suma = 0
            denominador = 0
            for i in semana:
                if not np.isnan(listaDeNO2[i]):         #if listaDeNO2[i]!="NaN":
                    suma += listaDeNO2[i]
                    denominador += 1
            if denominador == 0:
                listaPromedios.append(0)
            else:
                listaPromedios.append(suma/denominador)
    return listaPromedios

def obtener_promedio(fechas, listaDeSemanas, a, b, c, d):
    """FUNCIÓN PRINCIPAL:"""
    start, end = buscarPrimeryUltimoLunes(fechas)
    fechasInicio = (crearListaDeLunes(start, end))[:-1]
    aMean = calcularPromediosSemanales(listaDeSemanas, a)
    bMean = calcularPromediosSemanales(listaDeSemanas, b)
    cMean = calcularPromediosSemanales(listaDeSemanas, c)
    dMean = calcularPromediosSemanales(listaDeSemanas, d)
    return fechasInicio, aMean, bMean, cMean, dMean

# 07 PROMEDIOS Anuales #############################################################################


def busca_anios(listaFechas, anio, inicio):
    """FUNCIÓN AUXILIAR: Devuelve una lista de indices que corresponden con el anio ingresado
        Arranca en inicio para no recorrer la lista entera"""
    indices = []
    i = inicio
    while True:
        if i == len(listaFechas):
            return indices
        elif dt.datetime.strftime(listaFechas[i], "%Y") != f"{anio}":
            return indices
        elif dt.datetime.strftime(listaFechas[i], "%Y") == f"{anio}":
            indices.append(i)
            i += 1


def lista_anios(fechas, prin, fin):
    """
    Devuelve una lista con largo de los anios de prin a fin.
    Para cada anio tiene una lista, que poseen los indices en donde comienza y termina cada anio lista fechas
    """
    anios = list(range(int(prin), int(fin)+1))
    lista_anios_completa = []
    arranque = 0
    for anio in anios:
        indices = busca_anios(fechas, anio, arranque)
        if len(indices) > 0:
            lista_anios_completa.append([indices[0], indices[-1]])
            arranque = indices[-1]+1
        else:
            lista_anios_completa.append([0, 0])
    return anios, lista_anios_completa


def promedioanual(CeNO2, CoNO2, BoNO2, PaNO2, anios):
    """Genera un promedio de todos las emisiones del gas para los indices dados para cada anio"""
    promanu = []
    for anio in anios:
        num = 0
        den = 0
        for i in range(anio[0], anio[1]):
            if not np.isnan(CeNO2[i]):
                num += CeNO2[i]
                den += 1
            if not np.isnan(CoNO2[i]):
                num += CoNO2[i]
                den += 1
            if not np.isnan(BoNO2[i]):
                num += BoNO2[i]
                den += 1
            if not np.isnan(PaNO2[i]):
                num += PaNO2[i]
                den += 1
        promanu.append(num/den)
    return promanu

def obtener_promedio_anual(fechas,CeNO2, CoNO2, BoNO2, PaNO2):
    """FUNCIÓN PRINCIPAL: Para cada anio entre inicio y fin calcula el promedio de emision del NO2
    y lo devuelve en formato lista"""
    inicio = dt.datetime.strftime(fechas[0], "%Y")
    fin = dt.datetime.strftime(fechas[-1], "%Y")
    anios, indices_anios = lista_anios(fechas, inicio, fin)
    mean_anual = promedioanual(CeNO2, CoNO2, BoNO2, PaNO2, indices_anios)
    return mean_anual

# 07 RATIOS DE EMISIÓN #############################################################################

def crearListasDeRatios(promedio_anual, fechasInicio, CeMeansem, CoMeansem, BoMeansem, PaMeansem, factor):
    """
    Para la emision promedio semanal, genera el ratio de emision semanal relativizado al promedio anual. 
    Recibe la listas de prom anuales y semanales y ademas la lista de fechas inicio para poder 
    relacionar una lista con la otra.
    Devuelve un diccionario con los nombres de las estaciones como keys y como values la lista de los ratios
    """
    anios = list(range(int(dt.datetime.strftime(fechas[0], "%Y")), int(
        dt.datetime.strftime(fechas[-1], "%Y"))+1))

    CeRadios, CoRadios, BoRadios, PaRadios = [], [], [], []
    for i in range(len(fechasInicio)):
        for j in range(len(anios)):
            if int(dt.datetime.strftime(fechasInicio[i], "%Y")) == anios[j]:
                CeRadios.append((CeMeansem[i]/promedio_anual[j])*factor)
                CoRadios.append((CoMeansem[i]/promedio_anual[j])*factor)
                BoRadios.append((BoMeansem[i]/promedio_anual[j])*factor)
                PaRadios.append((PaMeansem[i]/promedio_anual[j])*factor)
    ratios = {'LA BOCA': BoRadios, 'CENTENARIO': CeRadios,
              'CORDOBA': CoRadios, 'PALERMO': PaRadios}

    return ratios

#? 07 Lectura de Arch Estaciones #############################################################################


def cargo_datos_estaciones(ubicacion_arch):
    """
    A partir del archivo de las estaciones genera distintas listas de utilidad para los mapas
    """
    coordenadas = []
    valoresx = []
    valoresy = []
    nombre_estacion = []
    with open(ubicacion_arch, 'r', encoding="utf8") as archivo:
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
    from datetime import datetime, timedelta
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

#? 07 Mapa Folium Final #############################################################################


def mapa_fecha(nombre_estacion, coordenadas, promx, promy, gas, ratios, fecha, todas=False):
    """
    Funcion que crea mapas para las estaciones.
    Permite con el parametro todas, generar la totalidad de las fotos de mapas semana a semana
    Ademas permite ingresar una determinada semana y generar un mapa para la misma
    """
    colores = ['red', 'blue', 'green', 'purple']

    if todas == True:
        fecha_final = len(fechasInicio)
        fecha_inicial = 0
    elif todas == False:
        if isinstance(fecha, str):
            fecha = calculo_fecha_desde_semanas(fecha)
        fecha_final = fecha+1
        fecha_inicial = fecha

    # for j in range(len(fechasInicio)):
    for j in range(fecha_inicial, fecha_final):
        m = folium.Map(location=[promy, promx], zoom_start=12.5)
        fecha = calculo_fecha_desde_semanas(j)
        for i in range(len(coordenadas)):
            if not np.isnan(ratios[nombre_estacion[i]][j]):
                folium.Marker(coordenadas[i],
                              # popup=f"<i>Estacion {nombre_estacion[i]}</i>",
                              tooltip=f"Estacion {nombre_estacion[i]}",
                              icon=folium.Icon(color=colores[i], icon="info-sign")).add_to(m)
                folium.Circle(
                    radius=ratios[nombre_estacion[i]][j],
                    location=coordenadas[i],
                    tooltip=f"Emision de {gas} en la semana del {fecha}",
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
                    tooltip=f"No emision de {gas} en la semana del {fecha}",
                    color="black", fill=True, fill_color="#3186cc").add_to(m)
            # m.save("figuras/mapa_" + str(fecha)+".html")
    return m

# ? 07 Mapa Folium Version 2.0


def mapa_longitudinal(coordenadas, nombre_estacion):
    """
    Funcion que crea mapas para las estaciones a lo largo del tiempo. 
    """
    from datetime import datetime, timedelta
    from folium import plugins

    ratios_heat = crearListasDeRatios(
        promedio_anual, fechasInicio, CeMeansem, CoMeansem, BoMeansem, PaMeansem, 0.8)

    initial_data = coordenadas

    move_data = np.random.normal(size=(4, 2)) * 0

    data = [(initial_data + move_data * i).tolist()
            for i in range(len(fechasInicio))]

    # nombre_estacion = ['LA BOCA', 'CENTENARIO', 'CORDOBA', 'PALERMO']
    # weight = [1, 0.5, 0.1]  # default value
    for i in range(len(data)):
        for e in range(len(data[i])):
            data[i][e].append([ratios_heat[nombre_estacion[e]][i]])

    dias = []
    for e in fechasInicio:
        dias.append(datetime.strftime(e, "%Y-%m-%d"))

    m = folium.Map([promy, promx], tiles="CartoDB Dark_Matter", zoom_start=13)
    hm = plugins.HeatMapWithTime(data, gradient={
        0.0: 'blue', 0.2: 'lime', 0.4: 'yellow', 0.6: 'orange', 0.8: 'red'}, min_opacity=0.4, max_opacity=2, radius=50, index=dias)

    hm.add_to(m)
    return m


# ?08  MATPLOTLIB #########################################################################


def crearGraficoPlot(fechasInicio, CeMean, CoMean, BoMean, PaMean, suavizado=False):
    """plotea los promedios semanales (CeMean,CoMean,BoMean,PaMean), en función
    del tiempo (fechas de inicio). Con el parametro suavizado genera un ajuste para
    que no tenga forma de pico el grafico y sea mas suave los cambios mediante un ajuste. """
    fig, ax = plt.subplots(figsize=(12, 6))
    plt.xticks(rotation=45)
    from matplotlib.ticker import MaxNLocator
    import matplotlib.dates as mdates
    from scipy.signal import savgol_filter
    ax.margins(x=0.02)
    ax.set_title(f'Promedio Semanal de Emision de NO2',
                 fontdict={'fontsize': 18, 'fontweight': 'bold'})
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y %b'))
    ax.xaxis.set_major_locator(MaxNLocator(nbins=30))
    for tick in ax.xaxis.get_major_ticks():
        tick.label.set_fontsize(7)
        tick.label.set_fontsize('medium')
    if suavizado == False:
        plt.plot(fechasInicio, CeMean, "g", label="Centenario")
        plt.plot(fechasInicio, CoMean, "r", label="Córdoba")
        plt.plot(fechasInicio, BoMean, "b", label="La Boca")
        plt.plot(fechasInicio, PaMean, "p", label="Palermo")
    elif suavizado == True:
        plt.plot(fechasInicio, savgol_filter(
            CeMean, 51, 3), "green", label="Centenario")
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
    # plt.savefig("Ploting.pdf")
    return print("ok! Gráfico creados!")

#? ##########################################################################


def crearGraficoScatter(fechasInicio, CeMean, CoMean, BoMean, PaMean):
    """
    Plotea de manera las emisiones pasadas, en función del tiempo.
    """
    fig, ax = plt.subplots(figsize=(12, 6))
    plt.xticks(rotation=45)
    # print(fechasInicio)
    from matplotlib.ticker import MaxNLocator
    import matplotlib.dates as mdates
    ax.margins(x=0.02)
    ax.set_title(f'Promedio Semanal de Emision de NO2',
                 fontdict={'fontsize': 18, 'fontweight': 'bold'})
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y %b'))
    ax.xaxis.set_major_locator(MaxNLocator(nbins=30))
    for tick in ax.xaxis.get_major_ticks():
        tick.label.set_fontsize(7)
        tick.label.set_fontsize('medium')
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
    # plt.savefig("Ploting.pdf")
    plt.show()
    return print("ok! Gráfico creados!")

# 08  Scatter Interactivo con Pyexpress ########################################################################


def py_scatter_numpy(fechasInicio,  CeMeansem, CoMeansem, BoMeansem, PaMeansem):
    """
    Plotea de manera interactiva las emisiones pasadas, en función del tiempo.
    """
    import math
    import numpy as np
    fechas = fechasInicio + fechasInicio + fechasInicio + fechasInicio
    emision = CeMeansem + CoMeansem + BoMeansem + PaMeansem
    emision = [float(x) if isinstance(x, float) else 0.0 for x in emision]
    emision = [0 if math.isnan(x) else x for x in emision]

    estacion = ['CENTENARIO']*(len(CeMeansem)) + ['CORDOBA']*len(CoMeansem) + [
        'LA BOCA']*(len(BoMeansem)) + ['PALERMO']*len(PaMeansem)

    # print(emision)
    Ar_data = np.array([fechas, emision, estacion]).T
    fields = ['fechasInicio',  'Emision', 'Estacion']

    import plotly.express as px

    datafig = px.scatter(x=Ar_data[:, fields.index('fechasInicio')].tolist(),
                         y=Ar_data[:, fields.index('Emision')].tolist(),
                         color=Ar_data[:, fields.index('Estacion')].tolist(),
                         size=Ar_data[:, fields.index('Emision')].tolist(), labels={'x': 'Fecha', 'y': 'Emision NO2', 'color': 'Estacion'})
    datafig.show()


# Grafico de Emision NO2 en Subplots #############################################################################

def listToInt_ceros(lista):
    """Para la lista pasada transforma los valores a int o a ceros"""
    listaInt = []
    for i in lista:
        try:
            if i == "<0.05" or i == "< 0.05" or i == "<0.04":
                listaInt.append(0.025)
            elif i == "<0.5":
                listaInt.append(0.05)
            else:
                listaInt.append(int(i))
        except:
            # listaInt.append("NaN")
            listaInt.append(0)
    return listaInt


def crearListasgas_ceros(archivocsv):
    """ Similar a crear lista de gas pero con nueva transformacion de las listas de las estaciones"""
    centenarioNoInt, cordobaNoInt, bocaNoInt, palermoNoInt = crearListasStrNO2(
        archivocsv)
    centenarioNO2 = listToInt_ceros(centenarioNoInt)
    cordobaNO2 = listToInt_ceros(cordobaNoInt)
    bocaNO2 = listToInt_ceros(bocaNoInt)
    palermoNO2 = listToInt_ceros(palermoNoInt)
    return centenarioNO2, cordobaNO2, bocaNO2, palermoNO2


def crearGraficoScatter_totales(fechas, CeNO2_ceros, CoNO2_ceros,BoNO2_ceros, PaNO2_ceros):
    """Funcion que genera distintos subplots para cada estacion, graficando la emision de NO2
    en funcion del tiempo."""                                
    estacion = [CeNO2_ceros, CoNO2_ceros,
                BoNO2_ceros, PaNO2_ceros]
    nombre_estacion = ['CENTENARIO', 'CORDOBA', 'LA BOCA', 'PALERMO']
    colores = ['g', 'r', 'b', 'y']
    nrow = 4
    ncol = 1
    fig, axes = plt.subplots(nrow, ncol, sharex='col', sharey=True, figsize=(16, 15))
    count = 0

    for i in axes:
        i.margins(x=0)
        i.scatter(fechas, estacion[count], color=colores[count], s=1)
        from matplotlib.ticker import MaxNLocator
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
    plt.setp
    plt.xlabel("Fecha",
               fontdict={'fontsize': 14, 'fontweight': 'bold'})
    plt.suptitle(
        "Emision de NO2 a lo largo de los años en las distintas estaciones")
    plt.show()

    return print("ok! Gráfico creados!")

#09 SENSOR APAGADO#####################################################################


def posMayor(lista):
    """Recibe una lista y devuleve la posición del número entero deuna lista de enteros.Función auxiliar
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
    """recibe tres lista de mediciones de NO2, cuenta la cantidad medición en la que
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
    coordenadas, nombre_estacion, promx, promy = cargo_datos_estaciones('estaciones-ambientales.csv')
    # colores = ['red', 'purple', 'blue', 'green']
    colores = ['red', 'blue', 'green', 'purple']
    zeros, competidores = estadistica_gral(CeNO2, CoNO2, BoNO2, PaNO2)
    upSortpeq(zeros, competidores, coordenadas, colores)
    print(competidores)
    print(zeros)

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


#06 FOLIUM############################################################################

# practica con folium
# locCe=[-34.6066080998154,-58.4320717652753]
# locCo=[-34.5995643433432,-58.391552893462]
# locBo=[-34.6252584813295,-58.3663735070165]
# locPa=[-34.5834529467442,-58.4053598727298]
# meanLoc=[-34.60372096780807,-58.3988395096209]
#
# mapa=folium.Map(location=meanLoc,zoom_start=13)
# folium.CircleMarker(location=locCe,
#    radius=100,
#    popup="Centenario",
#    tooltip="Centenario",
#    color="red",
#    fill=True,
#    fill_color="#3186cc",
# ).add_to(mapa)
# folium.CircleMarker(
#    location=locCo,
#    radius=100,
#    popup="Córdoba",
#    tooltip="Córdoba",
#    color="blue",
#    fill=True,
#    fill_color="#3186cc",
# ).add_to(mapa)
# folium.CircleMarker(
#    location=locBo,
#    radius=100,
#    popup="La Boca",
#    tooltip="La Boca",
#    color="green",
#    fill=True,
#    fill_color="#3186cc",
# ).add_to(mapa)
# folium.CircleMarker(
#    location=locPa,
#    radius=100,
#    popup="Palermo",
#    tooltip="Palermo",
#    color="yellow",
#    fill=True,
#    fill_color="#3186cc",
# ).add_to(mapa)
# mapa.save("C:/Users/George/Downloads/mapa_test.html")


# %% ###################? Corrida General
archivocsv = "calidad-aire.csv"
archivoEstaciones = "estaciones-ambientales.csv"

# 01 Fechas
fechas = convertir_fechas(archivocsv)

# 02 NO2
CeNO2, CoNO2, BoNO2, PaNO2 = crearListasNO2(archivocsv)

# 03 UPSORT
# lento, se recomienda guardar las lisas
# upSort(fechas, CeNO2, CoNO2, BoNO2, PaNO2)
# 03 bis
# guardar_listas(fechas, CeNO2, CoNO2, BoNO2, PaNO2)
# fechas, CeNO2, CoNO2, BoNO2, PaNO2 = leer_listas()

# 03 QUICKSORT
# mas rapido, no es necesario guardar
quickSort(fechas, CeNO2, CoNO2, BoNO2, PaNO2)


# 04 Semanas
listaDeSemanas = extraer_semanas(fechas)

# 06 Promedios Semanal y anual
fechasInicio, CeMeansem, CoMeansem, BoMeansem, PaMeansem = obtener_promedio(
    fechas, listaDeSemanas, CeNO2, CoNO2, BoNO2, PaNO2)
promedio_anual = obtener_promedio_anual(CeNO2, CoNO2, BoNO2, PaNO2)

# 07 Mapas semanales
ratios = crearListasDeRatios(
    promedio_anual, fechasInicio, CeMeansem, CoMeansem, BoMeansem, PaMeansem, 1000)

# 07 Carga de estaciones
coordenadas, nombre_estacion, promx, promy = cargo_datos_estaciones(
    'estaciones-ambientales.csv')
print("Termine de procesar")


# ? 08 Graficos
# %% #todo Mapa Coordenadas
m = mapa_fecha(nombre_estacion, coordenadas, promx, promy,
               'NO2', ratios, 300)  # probar 200, 400,157,'2020-05-18'
m

# todo Grafico Plot y Scatter

crearGraficoPlot(fechasInicio, CeMeansem, CoMeansem,
                 BoMeansem, PaMeansem, suavizado=False)
crearGraficoScatter(fechasInicio, CeMeansem, CoMeansem, BoMeansem, PaMeansem)

# %% #todo Grafico de emisiones totales

archivoAire = "calidad-aire.csv"
# 01 Fechas
fechas = convertir_fechas(archivoAire)  # Mismas que antes
# 02 NO2
CeNO2_ceros, CoNO2_ceros, BoNO2_ceros, PaNO2_ceros = crearListasgas_ceros(
    archivoAire)

# 03 UPSORT
quickSort(fechas, CeNO2_ceros, CoNO2_ceros, BoNO2_ceros, PaNO2_ceros)

crearGraficoScatter_totales(fechas, CeNO2_ceros, CoNO2_ceros,
                            BoNO2_ceros, PaNO2_ceros)


# %% # todo Grafico Scatter Pyexp

# Emisiones totales
# py_scatter_numpy(fechas,  CeNO2, CoNO2, BoNO2, PaNO2)  # Totales

# Promedios Emisiones semanales
py_scatter_numpy(fechasInicio,  CeMeansem, CoMeansem,
                 BoMeansem, PaMeansem)  # Semanales


# %% #todo Mapa Logintudinal
m = mapa_longitudinal(coordenadas, nombre_estacion)
m

#%% #todo Mapa de Toxicidad

m = mapa_toxico(CeNO2, CoNO2, BoNO2, PaNO2)
m


# BONUS TRACK #################################################################################
###############################################################################################

# UPSORT ######################################################################################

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
