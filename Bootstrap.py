# Bootstrap
from random import random
import numpy as np
import math

def obtener_mtra_bootstrap(datos):
    n = len(datos)
    muestra = np.random.choice(datos, size=n, replace=True)
    return muestra


def obtener_mediana_bootstrap(datos): #Este es el estimador que nos dieron en el parcial 3. Acá puedo tener la media, la varianza o la desviacion estandar.
    datos.sort()
    return (datos[7] + datos[8]) / 2 #Si fuera impar, es n+1/2

def obtener_varianza_bootstrap(datos):
    n = len(datos)
    media = np.mean(datos)
    varianza = sum((x - media) ** 2 for x in datos) / n
    return varianza

def obtener_desviacion_estandar_bootstrap(datos):
    varianza = obtener_varianza_bootstrap(datos)
    return math.sqrt(varianza)

def obtener_media_bootstrap(datos):
    return np.mean(datos)

#################
datos = np.array([2, 4, 6, 7, 11, 21, 81, 90, 105, 121])

def media_truncada(datos):
    datos_sorted = np.sort(datos)
    # borra el primero y el último EN ESTE CASO REEMPLAZAR
    recortados = datos_sorted[1:-1]
    return np.mean(recortados)

def estimar_var_bootstrap(datos, N=1000):
    # estimador sobre datos originales
    theta_hat = media_truncada(datos)

    # muestras bootstrap
    thetas_bt = []
    for _ in range(N):
        muestra_bt = obtener_mtra_bootstrap(datos)
        thetas_bt.append(media_truncada(muestra_bt))

    thetas_bt = np.array(thetas_bt)

    # Var bootstrap = promedio de (theta_bt - theta_hat)^2
    var_bt = np.sum((thetas_bt - theta_hat) ** 2) / N
    return var_bt

var_estimada = estimar_var_bootstrap(datos, N=1000)
print(f"Var bootstrap(media truncada) = {var_estimada:.4f}")
#################

def ejercicio_ejemplo1():
    muestra = [27, 25, 80, 79, 61, 55, 31, 35, 60, 8, 87, 89, 41, 90, 96, 63]
    muestra.sort()
    mediana_fe = (muestra[7] + muestra[8]) / 2
    N = 5000
    # obtenemos las muestras bootstrap
    muestras_bt = []
    for i in range(N):
        muestras_bt.append(obtener_mtra_bootstrap(muestra))

    # obtener mediana de cada mustra bootstrap
    medianas_bt = []
    for i in range(N):
        medianas_bt.append(obtener_mediana_bootstrap(muestras_bt[i])) #REEMPLAZAR por el estimador correspondiente. Puede ser media, varianza, desviacion estandar o mediana.

    medianas_bt = np.array(medianas_bt)
    return sum((medianas_bt - mediana_fe) ** 2) / N


def ejercicio_ejemplo2():
    muestra = np.array([27, 25, 80, 79, 61, 55, 31, 35, 60, 8, 87, 89, 41, 90, 96, 63])
    muestra.sort()
    media_muestral = np.mean(muestra)
    varianza_fe = sum((muestra - media_muestral) ** 2) / 16
    N = 5000
    # obtenemos las muestras bootstrap
    muestras_bt = []
    for i in range(N):
        muestras_bt.append(obtener_mtra_bootstrap(muestra))

    # obtener varianza de cada muestra bootstrap
    varianzas_bt = []
    for i in range(N):
        varianzas_bt.append(obtener_varianza_bootstrap(muestras_bt[i]))

    varianzas_bt = np.array(varianzas_bt)
    return sum((varianzas_bt - varianza_fe) ** 2) / N


print("Ejercicio")
print("ECM(mediana) =", ejercicio_ejemplo1())
print("Ejercicio")
print("ECM(varianza) =", ejercicio_ejemplo2())
