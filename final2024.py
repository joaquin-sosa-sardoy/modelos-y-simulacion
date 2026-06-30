#Final 2024
import numpy as np
from scipy import stats
from scipy.stats import binom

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
    

freqs = [5, 10, 15, 20]
data = np.repeat([0,1,2,3], freqs) 
valores = [0, 1, 2, 3]

def pmf_binomial(valores, p):
    return binom.pmf(valores, 3, p)

def param_estimator_vacio(data):
    return {}

# Printeo de estadistico y p-valor + decision
def testX(N, alfa=0.01): #REEMPLAZAR alfa por lo de rechazo
    T_obs, p_valor = chi_square_pvalue_sim_generic(
        data, valores, pmf_binomial, param_estimator_vacio,
        fixed_params={'p': 0.75}, Nsim=N
    )
 
    print(f"Estadístico T_obs = {T_obs:.4f}")
    print(f"p-valor estimado (N={N} simulaciones) = {p_valor:.4f}")
 
    if p_valor < alfa:
        print(f"A nivel de significancia alfa={alfa}, se RECHAZA H0.")
    else:
        print(f"A nivel de significancia alfa={alfa}, NO se rechaza H0.")
 
    return T_obs, p_valor

###############################################################################
# OTRA FORMA MAS SIMPLE:

def chi_square_pvalue_sim(N_obs, p, n, Nsim=10000):
    """
    estima el p-valor del test X^2 por simulacion
    Parametros:
    N_obs : array de frecuencias observadas (tamaño k)
    p: array de probabilidades bajo H0 (tamaño k)
    n : tamaño de la muestra
    Nsim: numero de simulaciones
    
    retorna : p-valor estimado
    """
    k = len(N_obs)
    E = n* np.array(p)
    T_obs= np.sum((N_obs-E)**2/E) # estadisticvo obs
    
    count = 0
    
    for _ in range(Nsim):
        ##genera muestras bajo H0
        muestra = np.random.choice(k,size=n, p=p) 
        ## frecuencioaqs simuladas
        Nj = np.array([np.sum(muestra == j) for j in range(k)])
        
        ## estadistico simulado
        T_sim = np.sum((Nj-E)**2/E)
        
        if T_sim >= T_obs:
            count +=1
            
    return count/Nsim

N_obs = [5, 10, 15, 20]
valores = np.arange(0,4) # 0,1,2,3
p = binom.pmf(valores, 3, 0.75)
n = 50

p_valor = chi_square_pvalue_sim(N_obs, p, n, Nsim=10000)
