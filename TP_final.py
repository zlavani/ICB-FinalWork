# %%
import csv
import datetime as dt

#01 FECHAS##########################################################################

def crearListasCrudasDeFechasYHoras(archivoCsv):
    with open(archivoCsv, "rt") as archivo:
        filas=csv.reader(archivo)
        next(filas)
        fechasStr=[]
        horasInt=[]
        for i in filas:
            fechasStr.append(i[0][:2]+i[0][2:5]+i[0][5:9])
            horasInt.append(int(i[1]))
    return fechasStr,horasInt

def pasarFechasAFormatoDatetime(lista):
    fechasDatetime=[]
    for i in lista:
        fechasDatetime.append(dt.datetime.strptime(i,"%d%b%Y"))
    return fechasDatetime

def sacarDiasDeHorasMayoresA24(listaHorasInt):
    horas=[]
    dias=[]
    for i in listaHorasInt:
        if i>=24:
            horas.append(i%24)
            dias.append(i//24)
        else:
            horas.append(i)
            dias.append(0)
    return horas,dias

#FUNCIÓN PRINCIPAL#
def convertir_fechas(archivoCsv):
    fechasStr,horasInt=crearListasCrudasDeFechasYHoras(archivoCsv)
    fechasDatetime=pasarFechasAFormatoDatetime(fechasStr)
    horas,dias=sacarDiasDeHorasMayoresA24(horasInt)
    fechas=[]
    for i in range(len(fechasDatetime)):
        fechas.append(fechasDatetime[i]+dt.timedelta(days=dias[i],hours=horas[i]))
    return fechas


# %%
archivoAire = "calidad-aire.csv"
archivoEstaciones = "estaciones-ambientales.csv"

# 01 Fechas
fechas = convertir_fechas(archivoAire)

# 02
