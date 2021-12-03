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

# 01 Fechas
#fechas=convertir_fechas(archivocsv)
#print(fechas)

# %%
#01 NO2##########################################################################

archivocsv = "calidad-aire.csv"
archivoEstaciones = "estaciones-ambientales.csv"

"""Recibe un archivo .csv, y devuelve la mediciones de NO2 aún como string"""
def crearListasStrNO2(archivoCsv):
    with open(archivoCsv,"rt") as archivoCsv:
        filas=csv.reader(archivoCsv)
        next(filas)
        NO2CeStr,NO2CoStr,NO2BoStr,NO2PaStr=[],[],[],[]
        for i in filas:
            NO2CeStr.append(i[3])
            NO2CoStr.append(i[6])
            NO2BoStr.append(i[9])
            NO2PaStr.append(i[12])
    return NO2CeStr,NO2CoStr,NO2BoStr,NO2PaStr

"""Recibe un lista de strings y devuelve una lista de enteros (y "NaN"s)"""
def procesarListasStrNO2 (lista):
    listaInt=[]
    for i in lista:
        try:
            if i=="<0.05":
                listaInt.append(0.025)
            else:
                listaInt.append(int(i))
        except:
            listaInt.append("NaN")
    return listaInt

"""FUNCIÓN PRINCIPAL: recibe un archivo csv y devuelve las listas de las mediciones de NO2 por cada estación"""
def crearListasNO2(archivocsv):            
    NO2CeStr,NO2CoStr,NO2BoStr,NO2PaStr=crearListasStrNO2(archivocsv)
    CeNO2=procesarListasStrNO2(NO2CeStr)
    CoNO2=procesarListasStrNO2(NO2CoStr)
    BoNO2=procesarListasStrNO2(NO2BoStr)
    PaNO2=procesarListasStrNO2(NO2PaStr)
    return CeNO2,CoNO2,BoNO2,PaNO2

print(crearListasNO2(archivocsv))
print(len(crearListasNO2(archivocsv)))
