# Segundo parcial. Joaquin Sosa - 45089031

from random import random
from math import exp
import math

# Ejercicio 2:

def varY():
    U = random()
    V = random()
    aux = int(V*10)+1
    if U < 0.2:
        if aux % 2 == 0:    
            return aux
    else:
         if aux % 2 != 0:
            return aux

# Ejercicio 3:

def exponencial_aux(lambd):
    U = random()
    return -math.log(1-U)/lambd

def rechazoX():
    while True:
        Y = exponencial_aux(2)
        U = random()
        c = 5.02
        if U < (-Y*math.exp(-Y) + math.exp(-Y) / c ):
            return Y

# Ejercicio 4:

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