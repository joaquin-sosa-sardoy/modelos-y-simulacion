from scipy.stats import binom

datos = [38, 144, 342, 287, 164, 25]
n = sum(datos) # numero total de observaciones
k = 6 # valores posibles de la variable
n_binom = 5

# estimación inicial del parámetro p
p_estim = sum(i*datos[i] for i in range(len(datos)))/(n_binom*n)

# probabilidades teóricas de cada valor de Bin(n_binom, p_estim)
probs = [binom.pmf(i, n_binom, p_estim) for i in range(k)]

# valores posibles de la variable
VAR_RANGE = range(k)

# estimador del parámetro p
def get_param(muestra):
    return sum(muestra)/(n_binom*n)

# frecuencias observadas en una muestra
def get_freqs(sample):
    return [sample.count(v) for v in VAR_RANGE]

# probabilidades de cada valor para Bin(n_binom, p)
def get_probs(p):
    return [binom.pmf(v, n_binom, p) for v in VAR_RANGE]

# genera una muestra de n variables Bin(n_binom, p_estim)
def get_sample():
    return list(binom.rvs(n_binom, p_estim, size=n))

# estadístico del test
def estadistico(N, p):
    return sum(
        (obs - n*esp)**2/(n*esp)
        for obs, esp in zip(N, p)
    )

freqs = datos # los datos son las frecuencias observadas
probs = get_probs(p_estim)

# valor del estadístico en los datos observados
t = estadistico(freqs, probs)

def sim(Nsim):
    p_valor = 0
    for _ in range(Nsim):
        muestra = get_sample()
        p_sim = get_param(muestra)
        
        freq_sim = get_freqs(muestra)
        probs_sim = get_probs(p_sim)

        if estadistico(freq_sim, probs_sim) >= t:
            p_valor += 1
    
    return p_valor/Nsim

N = 1000
print("\n***** Ejercicio 3 *****")
print(f"Estadístico: {t}")
print(f"p-valor por simulación ~ {sim(N)}")