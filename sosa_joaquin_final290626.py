# Final 29-06-26
# Sosa Joaquin - 45089031
import numpy as np
import random
import math
from scipy import stats

# Ejercicio 1:
# b)

def lambda_t(t):
    r = t % 6
    if r < 3:
        return 2 + (8/3)*r
    else:
        return 10 - (8/3)*(r - 3)

def VisitasParque(T):
    t = 0
    llegadas = []
    M = 10 
    while t < T:
        u1 = random.random()
        t += -math.log(u1) / M
        if t > T:
            break
        u2 = random.random()
        if u2 <= lambda_t(t) / M:
            llegadas.append(t)
    return llegadas

# c)
def EstimarProb():
    n = 0
    exitos = 0
    # desvio estandar del estimador de la proporcion sea menor a 0.01
    while n < 100 or math.sqrt((p*(1-p))/n) >= 0.01:
        visitas = VisitasParque(12)
        quedaVisitante = False
        for t in visitas:
            permanencia = -math.log(random.random()) / 4
            if t + permanencia > 12:
                quedaVisitante = True
                break
        if quedaVisitante:
            exitos += 1
        n += 1
        p = exitos / n

    return p, n, math.sqrt((p*(1-p))/n)

p, n, s = EstimarProb()

print("Estimación:", p)
print("Simulaciones:", n)
print("Desvío estándar:", s)

# Estimación: 0.4843875100080064
# Simulaciones: 2498
# Desvío estándar: 0.009999124264221393

# Ejercicio 2:
# b)
X = [12,15,11,14,12,10,45,13,12,11,14,15,10,11,12,52,13,14,12,11]
n = len(X)

def curtosis(muestra):
    media = sum(muestra)/len(muestra)
    # Misma suma que hicimos a mano
    m2 = sum((x-media)**2 for x in muestra)/len(muestra)
    m4 = sum((x-media)**4 for x in muestra)/len(muestra)
    return m4/(m2**2)

Ke = curtosis(X)

def sesgoCurtosis(N):
    suma = 0
    for _ in range(N):
        bootstrap = [random.choice(X) for _ in range(n)]
        suma += curtosis(bootstrap)
    return suma/N - Ke
print(sesgoCurtosis(1000))

# c)
def varianzaCurtosis(N):
    valores = []
    for _ in range(N):
        bootstrap = [random.choice(X) for _ in range(n)]
        valores.append(curtosis(bootstrap))
    media = sum(valores)/N
    var = sum((k-media)**2 for k in valores)/(N-1)
    return var
print(varianzaCurtosis(1000))


# Ejercicio 3
# b)
def rechazoX():
   # c = (h(x) tq h'(x) = 0)). Es el maximo valor para los que se encuentre h'(x) = 0
   lamb = 1
   while True:
       U1 = random.random()
       W = (1/lamb) * math.log(1-U1)
       Y = W + 0 # a = 0 pues x>=0
       U2 = random.random()
       if U2 <= (2*math.exp(-Y)/(1+math.exp(-Y)**2)) / c * -lamb*math.exp(-lamb*Y):
           return Y
       
# c)
def simularX(N):
    valores = []
    for _ in range(N):
        x = rechazoX()
        valores.append(x)
    media = sum(valores)/N
    varianza = sum((x-media)**2 for x in valores)/(N-1)
    return media, varianza

# Obviamente no funciona pues no encontré correctamente el valor de c, pero la idea es esa.


# Ejercicio 4:
# Codigo reutilizado de los practicos 

def chi_square_pvalue_sim_generic(data, valores, pmf, param_estimator,
    fixed_params={}, Nsim=10000):
    """
    Test chi-cuadrado bootstrap/simulado con parámetros desconocidos.

    ```
    Parámetros:
    - data: muestra observada
    - valores: posibles valores (soporte discreto)
    - pmf: función pmf(x, **params)
    - param_estimator: función que recibe data y devuelve dict de params estimados
    - fixed_params: dict de parámetros conocidos
    - Nsim: número de simulaciones

    Retorna:
    - T_obs, p_valor
    """
    n = len(data)

    # frecuencias observadas
    N_obs = np.array([np.sum(data == v) for v in valores])

    # estimar parámetros en datos reales
    est_params = param_estimator(data)
    params = {**fixed_params, **est_params}

    p_teo = pmf(valores, **params)
    E = n * p_teo

    T_obs = np.sum((N_obs - E)**2 / E)

    count = 0
    for _ in range(Nsim):
        # simular con parámetros estimados originales
        muestra = np.random.choice(valores, size=n, p=p_teo)

        # reestimar parámetros
        est_params_sim = param_estimator(muestra)
        params_sim = {**fixed_params, **est_params_sim}
        # calcular probabilidades con nuevo parametro estimado
        p_sim = pmf(valores, **params_sim)
        # frecuencias simuladas
        N_sim = np.array([np.sum(muestra == v) for v in valores])
        E_sim = n * p_sim # esperanza simulada

        T_sim = np.sum((N_sim - E_sim)**2 / E_sim)

        if T_sim >= T_obs:
            count += 1

    return T_obs, count / Nsim
     
freqs = [41,78,52,21,8] #DATA DEL ARRAY
valores = [0, 1, 2, 3, 4]
data = np.repeat(valores, freqs) 

def param_estimator_vacio(data): #Si hay que estimar un parametro, no es vacio, es param_estimator_distribucion.
    return {}

def param_estimator_binomial(data):
     return {"p": np.mean(data)/8} #n=8

#Usamos este codigo para una binomial agrupada.
def pmf_binomial_agrupada(valores, n, p):
    return np.array([
        stats.binom.pmf(0, n, p),
        stats.binom.pmf(1, n, p),
        stats.binom.pmf(2, n, p),
        stats.binom.pmf(3, n, p),
        1 - stats.binom.cdf(3, n, p)   # P(X >= 4) para este caso
    ])

def pmf_binomial(valores, n, p):
    return stats.binom.pmf(valores, n, p)

# Printeo de estadistico y p-valor + decision
def testX(N, alfa=0.05):
    T_obs, p_valor = chi_square_pvalue_sim_generic(
        data, valores, pmf_binomial_agrupada, param_estimator_binomial,
        fixed_params={'n': 8}, Nsim=N
    )
 
    print(f"Estadístico T_obs = {T_obs:.4f}")
    print(f"p-valor estimado (N={N} simulaciones) = {p_valor:.4f}")
 
    if p_valor < alfa:
        print(f"A nivel de significancia alfa={alfa}, se RECHAZA H0.")
    else:
        print(f"A nivel de significancia alfa={alfa}, NO se rechaza H0.")
 
    return T_obs, p_valor

print(testX(10000, alfa=0.05))


###### CORRECCION:
#Joaquín,
#Comentarios sobre tu examen:
#Ej 1: correcto
#Ej 2: correcto
#Ej 3: La función está acotada por 2 porque es 2 / (1 + algo positivo)^2. Al no resolver eso no está la parte c)
#Ej 4: Faltan indicar los valores obtenidos para T. En la fórmula de papel escribís 1000 x p_i en el denominador de los sumandos de T, y en el numerador está (N_i - 200 x pi). 
#No estás indicando qué k usás, El estadístico no está dando el valor exacto. Es decir, b) no está correctamente desarrollado pero c) sí lo está. 