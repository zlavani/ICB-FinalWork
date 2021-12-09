#%% BONUS TRACK #################################################################################

# Funciones Adicionales y extras del TP_final

# UPSORT: Metodo mas intuitivo algoritmicamente pero lento, se recomienda guardar las listas una vez
# ordenadas con upSort(fechas, CeNO2, CoNO2, BoNO2, PaNO2)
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

# Breakpoint Guardar y Leer listas. UpSort demora mucho, con lo que se pueden guardar las lists ya ordenadas
# con upSort, con esta función.
# guardar_listas(fechas, CeNO2, CoNO2, BoNO2, PaNO2)  # Guardado de las listas
# fechas, CeNO2, CoNO2, BoNO2, PaNO2 = leer_listas() # Lectura de las listas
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


#EXTRA GRÁFICOS ##########################################################################################
from matplotlib.pyplot import autoscale
import numpy as np  # usada para detectar nans
import folium  # Libreria para mapas
from folium import plugins  # Distintos graficos de Folium
import datetime as dt
from datetime import datetime, timedelta
import plotly.express as px  # graficos desde otra libreria
import math  # usada para detectar nans
import csv
# from TP_final import cargo_datos_estaciones,crearListasDeRatios


# 08  Scatter Interactivo con Pyexpress 
def crearGraficoScatter_pyexpress(fechasInicio,  CeMeansem, CoMeansem, BoMeansem, PaMeansem):
    """
    Plotea de manera interactiva las emisiones pasadas, en función del tiempo.
    """
    fechas = fechasInicio + fechasInicio + fechasInicio + fechasInicio
    emision = CeMeansem + CoMeansem + BoMeansem + PaMeansem
    emision = [float(x) if isinstance(x, float) else 0.0 for x in emision]
    emision = [0 if math.isnan(x) else x for x in emision]

    estacion = ['CENTENARIO']*(len(CeMeansem)) + ['CORDOBA']*len(CoMeansem) + [
        'LA BOCA']*(len(BoMeansem)) + ['PALERMO']*len(PaMeansem)

    Ar_data = np.array([fechas, emision, estacion]).T
    fields = ['fechasInicio',  'Emision', 'Estacion']
    datafig = px.scatter(x=Ar_data[:, fields.index('fechasInicio')].tolist(),
                         y=Ar_data[:, fields.index('Emision')].tolist(),
                         color=Ar_data[:, fields.index('Estacion')].tolist(),
                         size=Ar_data[:, fields.index('Emision')].tolist(), labels={'x': 'Fecha', 'y': 'Emision NO2', 'color': 'Estacion'})
    datafig.show()


# 09 Mapa del promedio de emision de NO2 total  
def cargo_datos_estaciones_1(ubicacion_arch):
    """
    A partir del archivo de las estaciones genera distintas listas de utilidad para los mapas
    """
    coordenadas = []
    valoresx = []
    valoresy = []
    nombre_estacion = []
    # Lectura del archivo y se guardan los valores de interes en distintas listas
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


def mapa_promedios_totales_estacion(CeNO2, CoNO2, BoNO2, PaNO2):
    """Genera un mapa dependiendo de la toxicidad de cada estacion asigna distintos iconos y el radio es el promedio de emision"""
    coordenadas, nombre_estacion, promx, promy = cargo_datos_estaciones_1(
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
            tooltip=f"Emision de NO2 promedio fue de {round(zeros[j],2)}",
            color=colores[j],
            fill=True,
        ).add_to(m)
    return m

