import numpy as np
from scipy import stats
def chi2_stat(N_obs, p_teo):
    # calcula estadístico chi^2
    # uso: chi2_stat(N_obs, p_teo)
    n = np.sum(N_obs)
    E = n * p_teo
    return np.sum((N_obs - E)**2 / E)


def chi2_pvalue(T, df):
    # p-valor teórico chi^2
    # uso: chi2_pvalue(T, df)
    #df: degree of freedom
    return 1 - stats.chi2.cdf(T, df)
    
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
     
freqs = [5, 10, 15, 20] #DATA DEL ARRAY
valores = [0, 1, 2, 3] #Geometrica es [1,2,3,..]
data = np.repeat(valores, freqs) 

def param_estimator_vacio(data): #Si hay que estimar un parametro, no es vacio, es param_estimator_distribucion.
    return {}

def param_estimator_geometrica(data):
    return {'p': 1 / np.mean(data)}

def param_estimator_poisson(data):
    return {'lam': np.mean(data)}

def param_estimator_binomial(data):
     return {"p": np.mean(data)/8} #n=8

#fixed_params={'p': 0.4, 'kmax': max(valores)} Esto se reemplaza en lo que toma testX
def pmf_geometric(valores, p, kmax):
    p_arr = stats.geom.pmf(valores, p)
    p_arr[-1] = stats.geom.sf(kmax - 1, p)  
    return p_arr

#fixed_params={'lam': 3, 'kmax': max(valores)}
def pmf_poisson(valores, lam, kmax):
    p_arr = stats.poisson.pmf(valores, lam)
    p_arr[-1] = stats.poisson.sf(kmax - 1, lam)  
    return p_arr

def pmf_binomial(valores, n, p):
    return stats.binom.pmf(valores, n, p)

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
################################

#Llamar para que printee.
#testX()

################################ OTRA LLAMADA 
def estimador_p(data):
    return {"p": np.mean(data)/8} #n=8

T_obs, p_valor = chi_square_pvalue_sim_generic(data, valores, stats.binom.pmf, param_estimator=estimador_p, 
fixed_params={"n": 8},Nsim=10000)

print("T_obs =", T_obs)
print("p-valor =", p_valor)

np.random.seed(0)
print("***** Test Geometrica(p=0.4) *****")
testX(10000, alfa=0.20)
################################

#fixed_params={'n': 3, 'p': 0.75}
#param_estimator = param_estimator_vacio
# Comentario: p=0.75 va en fixed_params porque el enunciado te lo da. No hay nada que estimar, la distribución está completamente especificada.

#Caso 2: B(8,p)
#B(8,p) — p desconocido
#fixed_params={'n': 8}
#param_estimator = estimador_p  # estima p = mean(data) / 8

###################################

# # ¿En qué consiste la prueba de bondad de ajuste chi-cuadrado?
#Es un test de hipótesis que permite determinar si una muestra de datos observados es compatible con una distribución teórica propuesta (la hipótesis nula H0).
#Hipótesis
#H0:los datos provienen de la distribucioˊn propuestaH_0: los datos provienen de la distribución propuesta
#H1:los datos NO provienen de esa distribucionH_1: los datos NO provienen de esa distribución

#El estadístico
#T=∑((Oi−Ei)^2 ) / Ei
# i=1 to k 
#donde:

#k = cantidad de categorías o intervalos
#O_i = frecuencia observada en la categoría i (cuántos datos reales cayeron ahí)
#E_i = frecuencia esperada en la categoría i bajo H0

#Cálculo de las frecuencias esperadas
#Ei​=n⋅pi​
#donde n es el tamaño total de la muestra y p_i es la probabilidad teórica de la categoría i, según el modelo propuesto en H0.

#Decisión
#Bajo H0, T se distribuye aproximadamente como una χ² con k − 1 − m grados de libertad (m = cantidad de parámetros estimados de los datos).

#Se calcula el p-valor = P(χ² ≥ T_obs)
#Si p-valor < α (nivel de significancia) → se rechaza H0
#Si p-valor ≥ α → no hay evidencia suficiente para rechazar H0