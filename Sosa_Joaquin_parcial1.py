# Joaquin Sosa - 45.089.031 - Primer parcial

from numpy.random import uniform
from math import sqrt,exp

# Ejercicio 1 a)
def monte_carlo(N):

    f = lambda x : exp(-x + (exp(-x)))
    h = lambda y : 4*f(4*y-1)

    val = 0
    for _ in range(N):
        U = uniform()
        val += h(U)
    
    return val/N

print("\n***** Ejercicio 1b *****")
for n in [1000, 10000, 100000]:
    print(f"N° de sim = {n}, Integral ~ {monte_carlo(n)}")