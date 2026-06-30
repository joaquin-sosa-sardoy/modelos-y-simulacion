
from random import random
from math import exp
import math
from random import uniform
# Idea del metodo: Se genera X - f, como no se puede invertir facilmente, se genera un candidato Y - g y se acepta con probabilidad f(y) / c . g(y) donde  c garantiza que f(x) <= c. g(x)

# Ejercicio 3:

def exponencial_aux(lambd):
    U = random()
    return -math.log(1-U)/lambd

def rechazoX():
    c = 2.17
    while True:
        U1 = random()
        W = -math.log(1-U1)/0.5 #Este caso es exponencial. Si fuera Uniforme:  Y = uniform(a,b). Sirve solamente uniforme cuando es [a,b]. 
        # Si es [0,inf) no se puede usar uniforme. g(y) en uniforme es 1/(b-a)
        Y = W + 0 #a = 0 pues x>=0 en f(x). Si es [a,b], se hace Y = W + a
        U2 = random()
        if U2 < (0.5*Y**2*math.exp(-Y) / c ):
            return Y

print("---------- Ejercicio ----------")
def ejercicio():
    while True:
        Y = uniform()
        if uniform() < 16*(Y**2 - 2*Y**3 + Y**4):
            return Y
        
N = 10000
print(f"E(X) ~ {sum(ejercicio() for _ in range(N))/N}")

print("---------- Ejercicio ----------")

def codigoX(p):
    X = 10 #Esto es x_min. Empieza para una funcion en algo <= i <= algo. Tambien puede ser P(x=0) o P(x=i)
    prob = p
    F = prob
    U = uniform()
    while U >= F:
        prob = (1-p)*prob
        F += prob
        X += 1
    return X

N = 10000
#codigo(p) p = 0,5
print(f"E(X) ~ {sum(codigoX(0.5) for _ in range(N))/N}")

####################################
# Ejercicio 4 parcial 2

def jugador(p, lambd):
    intentos = 0
    tiempoTotal = 0
    while True:
        intentos += 1
        tiempoTotal += exponencial_aux(lambd)
        if random() < p: #Creo que es p aqui.
            break
    return tiempoTotal, intentos

# 4) b)
N = 10000
p = 0.4
lamb = 0.5
for _ in range(N):
    tiempo, intentos = jugador(p, lamb)
    print(f"Tiempo total: {tiempo/60} minutos, Intentos: {intentos}")

# 4) c) 
for _ in range(N):
    tiempoTotal, intentos = jugador(p, lamb)
    count = 0
    if intentos >= 3:
        count += 1
probabilidad = count / N
print(f"Probabilidad: {probabilidad}")