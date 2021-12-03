# %%
import csv
import datetime as dt

#? 01 FECHAS ##########################################################################


def crearListasCrudasDeFechasYHoras(archivoCsv):
    """ A partir del archivo csv pasado genera dos listas a partir de la columna con las fechas 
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
    Esta funcioon transforma la lista pasada con fechas a un formato Datetime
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

# FUNCIÓN PRINCIPAL


def convertir_fechas(archivoCsv):
    """ FUNCIÓN PRINCIPAL: que lee el csv y a partir del mismo lo que hace es generar una lista de fechas"""
    fechasStr, horasInt = crearListasCrudasDeFechasYHoras(archivoCsv)
    fechasDatetime = pasarFechasAFormatoDatetime(fechasStr)
    horas, dias = sacarDiasDeHorasMayoresA24(horasInt)
    fechas = []
    for i in range(len(fechasDatetime)):
        fechas.append(fechasDatetime[i] +
                      dt.timedelta(days=dias[i], hours=horas[i]))
    return fechas


#? 02 NO2 ##########################################################################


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
            listaInt.append("NaN")
    return listaInt


# FUNCIÓN PRINCIPAL
def crearListasNO2(archivocsv):
    """FUNCIÓN PRINCIPAL: recibe un archivo csv y devuelve las listas de las mediciones de NO2 por cada estación"""
    NO2CeStr, NO2CoStr, NO2BoStr, NO2PaStr = crearListasStrNO2(archivocsv)
    CeNO2 = procesarListasStrNO2(NO2CeStr)
    CoNO2 = procesarListasStrNO2(NO2CoStr)
    BoNO2 = procesarListasStrNO2(NO2BoStr)
    PaNO2 = procesarListasStrNO2(NO2PaStr)
    return CeNO2, CoNO2, BoNO2, PaNO2


#? 03 UPSORT #############################################################################

def minPos(lista):
    posMin = 0
    for i in range(len(lista)):
        if lista[i] < lista[posMin]:
            posMin = i
    return posMin


def upSort(fechas, a, b, c, d):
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

#? 03 Breakpoint  Guardar y Leer #############################################################################
#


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


archivocsv = "calidad-aire.csv"
archivoEstaciones = "estaciones-ambientales.csv"

# 01 Fechas
fechas = convertir_fechas(archivocsv)

# 02
CeNO2, CoNO2, BoNO2, PaNO2 = crearListasNO2(archivocsv)

# 03
upSort(fechas, CeNO2, CoNO2, BoNO2, PaNO2)

# 03 bis
guardar_listas(fechas, CeNO2, CoNO2, BoNO2, PaNO2)


print("Termine")
# %%
