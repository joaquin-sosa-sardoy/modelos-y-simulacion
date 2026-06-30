import numpy as np
import math

def estimar_integral_a_b(g, a, b, d=0.001, n_min=1000): # REEMPLAZAR d y n_min acorde para ejercicio: detener la simulacion cuando la desviacion estandar del estimador de la integral sea menor que d.
    """
    Parametros: 
    g: funcion a integrar
    a,b : limites de integracion
    d : error estandar maximo del estimador
    n_min : minimo numero de simulaciones
    Retorna:
    media: estimacion integral, Scuad : varianza muestral S^2 de g(U), n : numero de simulaciones
    """
    u = np.random.uniform(0,1)
    x = (b -a) *g(a+(b-a)*u) 
    
    media = x 
    Scuad = 0.0
    n= 1
    while n < n_min or np.sqrt(Scuad/n) > d:
        n+= 1
        u = np.random.uniform(0,1)
        x = (b -a) *g(a+(b-a)*u)
        
        media_ant = media
        media = media_ant + (x-media_ant) / n
        
        Scuad = Scuad*(1 -1/(n-1))+n*(media - media_ant)**2
        
    return media, Scuad, n
    
def funcion(x):
    return np.sin(x)/x # (REEMPLAZAR -> Funcion de ejemplo)
    
media, Scuad, n = estimar_integral_a_b(funcion, np.pi, 2*np.pi) ############# (REEMPLAZAR a,b) #ejemplo: estimar_integral_a_b(funcion, 0, 1)

print(media, math.sqrt(Scuad/n), n)

#########################################################################

def integralCeroInfinito_seq(g, d=0.01, n_min=100): #Si es [a, inf) debo agregar el parametro y luego llamarlo tambien. (o b tambien)
    """se simula por lo menos n_min veces,
      o hasta que desviacion estandar muestral del estimador de la integral de g se menor que d"""
    y = np.random.random()
    x = 1/y - 1 #sumar "a" si es [a, inf). Restar b - (1/y - 1) si es (-inf, b)
    z = g(x) / y**2 

    media = z
    Scuad = 0.0
    n = 1

    while n < n_min or math.sqrt(Scuad / n) > d:
        n += 1

        y = np.random.random()
        x = 1/y - 1
        z = g(x) / y**2

        media_ant = media
        media = media_ant + (z - media_ant)/n

        Scuad = Scuad * (1 - 1/(n-1)) + n*(media - media_ant)**2

    return media, Scuad, n
    
print("ejercicio")
g1 = lambda x: 3/(3 + x**4)
print(integralCeroInfinito_seq(g1, d=0.001, n_min=1000)) #debo agregar a o b si se agrega el parametro al principio de la funcion
# se agregaria asi : integralCeroInfinito_seq(g1, d=0.001, n_min=1000, a=2) o integralCeroInfinito_seq(g1, d=0.001, n_min=1000, b=2)
