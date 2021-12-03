# %%
import csv
import datetime as dt


#01 FECHAS##########################################################################

def datosCrudosFechasHoras(archivoCsv):
    with open(archivoCsv, "rt") as archivo:
        filas = csv.reader(archivo)
        next(filas)
        fechasNoDatetime = []
        horasInt = []
        for i in filas:
            fechasNoDatetime.append(i[0][:2]+"/"+i[0][2:5]+"/"+i[0][5:9])
            horasInt.append(int(i[1]))
    return fechasNoDatetime, horasInt


def fechasToDatetime(lista):
    fechasDatetime = []
    for i in lista:
        fechasDatetime.append(dt.datetime.strptime(i, "%d/%b/%Y"))
    return fechasDatetime


def horasDiasSeparados(listaHorasInt):
    horasCuradas = []
    diasExtras = []
    for i in listaHorasInt:
        if i >= 24:
            horasCuradas.append(i % 24)
            diasExtras.append(i//24)
        else:
            horasCuradas.append(i)
            diasExtras.append(0)
    return horasCuradas, diasExtras


def convertir_fechas(archivoCsv):
    fechasNoDatetime, horasInt = datosCrudosFechasHoras(
        archivoCsv)
    fechasDatetime = fechasToDatetime(fechasNoDatetime)
    horasCuradas, diasExtras = horasDiasSeparados(
        horasInt)
    fechasHorasDatetime = []
    for i in range(len(fechasDatetime)):
        fechasHorasDatetime.append(
            fechasDatetime[i]+dt.timedelta(days=diasExtras[i], hours=horasCuradas[i]))
    return fechasHorasDatetime


# %%
archivoAire = "calidad-aire.csv"
archivoEstaciones = "estaciones-ambientales.csv"

# 01 Fechas
fechas = convertir_fechas(archivoAire)

# 02
