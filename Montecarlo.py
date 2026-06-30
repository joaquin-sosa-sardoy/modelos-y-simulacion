# Montecarlo.
from numpy.random import uniform
from math import sqrt

# Ejercicio
def monte_carlo(N):

    #f = lambda x : funcion x tal cual
    #h = lambda y : funcion h(x)

    val = 0
    for _ in range(N):
        U = uniform()
        val += h(U)
    
    return val/N

print("\n*****  *****")
for n in [1000, 10000, 100000]:
    print(f"N° de sim = {n}, Integral ~ {monte_carlo(n)}")