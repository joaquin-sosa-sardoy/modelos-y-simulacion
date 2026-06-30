import numpy as np
from scipy import stats
def decision(p_value, alpha=0.05):
    """
    Devuelve la conclusion del test de hipotesis
    """
    if p_value < alpha:
        print(f"A un nivel de significancia alfa= {alpha}, se rechaza H0.")
    else :
        print(f"A un nivel de significancia alfa= {alpha}, no hay evidencia suficiente para rechazar H0.")

def chi_square_pvalue_sim_binomial_unknown_p(data, n_bin=8, Nsim=10000): #REEMPLAZAR n_bin por el parametro n de la binomial (acá 8) y Nsim por el numero de simulaciones deseado
    """
    Test chi-cuadrado con p-valor simulado para Binomial(n_bin, p)
    con p DESCONOCIDO (se reestima en cada simulación).

    Parámetros:
    - data: muestra observada
    - n_bin: parámetro n de la binomial (acá 8)
    - Nsim: número de simulaciones

    Retorna:
    - T_obs: estadístico observado
    - p_val: p-valor aproximado
    """
    n = len(data)
    valores = np.arange(0,n_bin+1)
    
    N_obs = np.array([np.sum(data == v) for v in valores]) #frec obs
    p_est = np.mean(data) / n_bin
    # probabilidades teoricas con p_est
    p_teo = stats.binom.pmf(valores, n_bin, p_est)
    E = n*p_teo # esperanza
    T_obs = np.sum((N_obs -E)**2/E)

    count = 0
    for _ in range(Nsim):
        # simular datos usando p estimado
        muestra = np.random.binomial(n_bin,p_est,size=n)
        
        #restimar p
        p_est_sim = np.mean(muestra)/ n_bin
        ## calcular probabilidades con nuevo p_est
        p_sim = stats.binom.pmf(valores, n_bin, p_est_sim)

        # frecuencias simuladas 
        N_sim= np.array([np.sum(muestra == v) for v in valores])
        

        E_sim = n*p_sim # esperanza simulada
        T_sim = np.sum((N_sim-E_sim)**2/E_sim)
        
        if T_sim >= T_obs:
            count +=1
            
    return T_obs, count/Nsim
    
data = np.array([6,7,3,4,7,3,7,2,6,3,7,8,2,1,3,5,8,7])

T_obs, pval = chi_square_pvalue_sim_binomial_unknown_p(data)

print("T_obs =", T_obs)
print("p-valor =", pval)

decision(pval)



def chi_square_pvalue_sim_generic(data, valores, pmf, param_estimator,
    fixed_params={}, Nsim=10000):
    """
    Test chi-cuadrado bootstrap/simulado genérico con parámetros desconocidos.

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

print("generica")
valores = np.arange(0, 9)

def estimador_p(data):
    return {"p": np.mean(data)/8}

T_obs, p_valor = chi_square_pvalue_sim_generic(data, valores, stats.binom.pmf, param_estimator=estimador_p, 
fixed_params={"n": 8},Nsim=10000)

print("T_obs =", T_obs)
print("p-valor =", pval)

decision(pval)
