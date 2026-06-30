# Poisson no homogeneo.

# Para el tramo 3: sabes que en t=5
# t=5 vale 20 y en t=9 vale 12. Entonces:
# λ(t) = λ(5) + (λ(9)−λ(5)/(9−5)) * (t-5)        
# = 20 + ((12 - 20)/4) *(t-5) = 20-2(t-5) = 30-2t
#Lo mismo para el tramo 1: en t=0t=0
#t=0 vale 5 y
#t=3 vale 20:
#λ(t) = 5+((20-5)/(3-0)) * (t-0) = 5+5t
#Es siempre la misma formula: punto inicial + pendiente * (t - t_inicio), donde la pendiente


#El método de adelgazamiento genera llegadas con tasa máxima λ∗
#λ∗ y acepta cada una con probabilidad λ(t)/λ∗
#λ(t)/λ∗. Si λ∗ es muy grande globalmente se rechaza mucho.
#La optimización consiste en subdividir el dominio en subintervalos y usar el máximo local de cada uno, reduciendo rechazos.

############## EJEMPLO 
import numpy as np

def lambda_t(t):
    if t <= 3:
        return 5 + 5*t
    elif t <= 5:
        return 20
    else:
        return 30 - 2*t

# Subintervalos: (t_inicio, t_fin, lambda_max_local)
subintervalos = [
    (0, 1, 10),
    (1, 2, 15),
    (2, 3, 20),
    (3, 5, 20),
    (5, 7, 20),
    (7, 9, 16),
]

def simular_jornada():
    """Simula una jornada completa, retorna lista de tiempos de llegada."""
    llegadas = []
    for (a, b, lam_max) in subintervalos:
        t = a
        while True:
            # tiempo hasta próximo evento con tasa lam_max
            t += np.random.exponential(1 / lam_max)
            if t > b:
                break
            # adelgazamiento: aceptar con prob lambda(t)/lam_max
            if np.random.uniform() < lambda_t(t) / lam_max:
                llegadas.append(t)
    return llegadas

def simular(Nsim=10000):
    # b) t in [0.5, 1.5] = 8:30 a 9:30
    conteos = []
    prob_cero = 0

    for _ in range(Nsim):
        llegadas = simular_jornada()
        n_intervalo = sum(1 for t in llegadas if 0.5 <= t <= 1.5)
        conteos.append(n_intervalo)
        if n_intervalo == 0:
            prob_cero += 1

    print(f"E[N(8:30-9:30)] ≈ {np.mean(conteos):.4f}  (teórico: 10)")
    print(f"P(N=0)          ≈ {prob_cero/Nsim:.6f}  (teórico: {np.exp(-10):.6f})")

simular()