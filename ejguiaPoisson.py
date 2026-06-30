import numpy as np
from scipy import stats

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
     
freqs = [6,2,1,9,7,5] #DATA DEL ARRAY #se agrupa el ultimo
valores = [0, 1, 2, 3, 4, 5] #Geometrica es [1,2,3,..]
data = np.repeat(valores, freqs) 

def param_estimator_poisson(data):
    return {'lam': np.mean(data)}

#fixed_params={'lam': 3, 'kmax': max(valores)}
def pmf_poisson(valores, lam, kmax):
    p_arr = stats.poisson.pmf(valores, lam)
    p_arr[-1] = stats.poisson.sf(kmax - 1, lam)  
    return p_arr

# Printeo de estadistico y p-valor + decision
def testX(N=10000, alfa=0.01): #REEMPLAZAR alfa por lo de rechazo
    T_obs, p_valor = chi_square_pvalue_sim_generic(
        data, valores, pmf_poisson, param_estimator=param_estimator_poisson,
        fixed_params={'kmax': max(valores)}, Nsim=N
    )
 
    print(f"Estadístico T_obs = {T_obs:.4f}")
    print(f"p-valor estimado (N={N} simulaciones) = {p_valor:.4f}")
 
    if p_valor < alfa:
        print(f"A nivel de significancia alfa={alfa}, se RECHAZA H0.")
    else:
        print(f"A nivel de significancia alfa={alfa}, NO se rechaza H0.")
 
    return T_obs, p_valor

testX()