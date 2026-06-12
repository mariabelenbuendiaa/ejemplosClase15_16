import numpy as np

# 1. Configurar la simulación y las tasas reales (ocultas para el algoritmo)
n_clientes = 10000
np.random.seed(42)
tasas_reales = {"Banner_A": 0.03, "Banner_B": 0.05, "Banner_C": 0.08}

# 2. Inicializar los parámetros bayesianos (Prior Beta(1,1) para cada banner)
alphas = {"Banner_A": 1, "Banner_B": 1, "Banner_C": 1}
betas = {"Banner_A": 1, "Banner_B": 1, "Banner_C": 1}

# Contadores para el reporte final del banco
conteos_asignacion = {"Banner_A": 0, "Banner_B": 0, "Banner_C": 0}
exitos_totales = {"Banner_A": 0, "Banner_B": 0, "Banner_C": 0}

# 3. Ciclo principal: Entra un cliente del banco a la App a la vez
for _ in range(n_clientes):
    # PASO BAYESIANO: Tomar una muestra aleatoria del Posterior de cada banner
    muestra_A = np.random.beta(alphas["Banner_A"], betas["Banner_A"])
    muestra_B = np.random.beta(alphas["Banner_B"], betas["Banner_B"])
    muestra_C = np.random.beta(alphas["Banner_C"], betas["Banner_C"])

    # El algoritmo elige el banner que tuvo la mayor probabilidad de éxito en este turno
    muestras = {"Banner_A": muestra_A, "Banner_B": muestra_B, "Banner_C": muestra_C}
    banner_elegido = max(muestras, key=muestras.get)

    # Registrar que le mostramos este banner al cliente
    conteos_asignacion[banner_elegido] += 1

    # SIMULACIÓN DEL COMPORTAMIENTO DEL CLIENTE: ¿Compra según su tasa real?
    tasa_real_banner = tasas_reales[banner_elegido]
    resultado_compra = np.random.rand() < tasa_real_banner

    # ACTUALIZACIÓN BAYESIANA EN TIEMPO REAL:
    if resultado_compra:
        alphas[banner_elegido] += 1  # Sumar éxito al Posterior
        exitos_totales[banner_elegido] += 1
    else:
        betas[banner_elegido] += 1  # Sumar fracaso al Posterior

# 4. Desplegar los resultados de la auditoría para el banco
print(f"--- REPORTE DE OPTIMIZACIÓN AUTOMÁTICA (CYBERLUNES) ---")
for banner in tasas_reales.keys():
    porcentaje_trafico = (conteos_asignacion[banner] / n_clientes) * 100
    print(f"{banner}:")
    print(f"  - Clientes asignados: {conteos_asignacion[banner]:,} ({porcentaje_trafico:.1f}% del tráfico)")
    print(f"  - Ventas conseguidas: {exitos_totales[banner]:,}")
print(f"\nTotal de inversiones captadas por el banco: {sum(exitos_totales.values()):,}")