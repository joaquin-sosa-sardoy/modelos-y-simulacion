import numpy as np
import math 
from numpy.random import uniform
from scipy.stats import norm

confianza = 0.95          # 95% (REEMPLAZAR -> nivel de confianza deseado)
alpha = 1 - confianza
z = norm.ppf(1 - alpha/2)

def montecarlo_ab(g, a, b, Niter=0):
    u = uniform()
    x = (b-a)*g(a + (b-a)*u)

    media = x
    SS = 0.0
    n = 1
    #100 porque hay minimo de 100 simulaciones, luego intervalo de confianza justo menor a 0.001s REEMPLAZAR 
    while ((n < 100 or z*np.sqrt(SS/n) >= 0.001) and not Niter) or (n < Niter):
        n += 1

        u = uniform()
        x = (b-a)*g(a + (b-a)*u)

        media_ant = media
        media = media_ant + (x-media_ant)/n

        SS = SS*(1 - 1/(n-1)) + n*(media-media_ant)**2

    return n, media, np.sqrt(SS), z*np.sqrt(SS/n)

def printInfo(n, media, S, L):
    print()
    print("-"*30)
    print(f"Datos generados : {n}"
        f"\nIntegral i): {media}"
        f"\nS = {S}"
        f"\nIC 95% = [{media - L}, {media + L}]"
    )
    print("-"*30)


# f = lambda x :   REEMPLAZAR por funcion original

print("\n***** Ej *****")
for N in [1000, 5000, 7000, 0]: # REEMPLAZAR NUMEROS DE ITERACIONES DESEADOS
    n, I, S, semiancho_IC = montecarlo_ab(f, 2, 3, N)

    printInfo(n, I, S, semiancho_IC)

###################################################
def MonteCarlo(N):      # item c) - N simulaciones fijas
    n, I, S, L = montecarlo_ab(f, a, b, Niter=N)
    printInfo(n, I, S, L)
    return I, (I-L, I+L)

def Integral(L):         # item d) - hasta lograr semiancho < L
    n, I, S, semiancho = montecarlo_ab(f, a, b, Niter=0, semiancho_objetivo=L)
    printInfo(n, I, S, semiancho)
    return n, I, (I-semiancho, I+semiancho)

#El estimador Iˉn
#Iˉn​ es un promedio de variables aleatorias i.i.d. con varianza finita, por lo que el Teorema Central del Límite garantiza que su distribución se aproxima a una Normal cuando n es grande, centrada en el verdadero valor I y con desvío estándar σ/n\sigma/\sqrt{n}
#σ/n​. Como σ es desconocida, se reemplaza por su estimador consistente S (la desviación estándar muestral), lo cual no afecta la validez asintótica. De ahí se despeja el intervalo Iˉn ± (z1−α/2) ⋅S / raiz de n
#(1−α)⋅100% contiene al verdadero valor de la integral.
 
###################################################


def montecarlo_0_inf(g, Niter=0): #Si fuera [a, inf) o (-inf, b) agregar el parametro y luego llamarlo tambien. (o b tambien)
    """
    Estima integral de 0 a infinito de g(x) dx
    usando cambio de variable t = 1/(1+x)
    """
    def h(t):
        x = (1-t)/t #se sumaria a o restaria b- ...
        return g(x) / t**2

    u = uniform()
    x = h(u)            

    media = x
    SS = 0.0
    n = 1
    while ((n < 100 or z*np.sqrt(SS/n) >= 0.001) and not Niter) or (n < Niter):
        n += 1

        u = uniform()
        x = h(u)

        media_ant = media
        media = media_ant + (x-media_ant)/n

        SS = SS*(1 - 1/(n-1)) + n*(media-media_ant)**2

    return n, media, np.sqrt(SS), z*np.sqrt(SS/n)

def printInfo(n, media, S, L):
    print()
    print("-"*30)
    print(f"Datos generados : {n}"
        f"\nIntegral i): {media}"
        f"\nS = {S}"
        f"\nIC 95% = [{media - L}, {media + L}]"
    )
    print("-"*30)

#g = lambda x: np.exp(-x) REEMPLAZAR por funcion original

for N in [1000, 5000, 7000, 0]:
    n, I, S, L = montecarlo_0_inf(g, N)
    printInfo(n, I, S, L)
