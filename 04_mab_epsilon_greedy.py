import numpy as np

# 1. Configurar la simulación y las tasas reales (ocultas para el algoritmo)
n_clientes = 10000
np.random.seed(42)
tasas_reales = {"Banner_A": 0.03, "Banner_B": 0.05, "Banner_C": 0.08}

# 2. Inicializar parámetros de epsilon-greedy
epsilon = 0.1
tasas_estimadas = {"Banner_A": 0.0, "Banner_B": 0.0, "Banner_C": 0.0}

# Contadores para el reporte final del banco
conteos_asignacion = {"Banner_A": 0, "Banner_B": 0, "Banner_C": 0}
exitos_totales = {"Banner_A": 0, "Banner_B": 0, "Banner_C": 0}

# 3. Ciclo principal: Entra un cliente del banco a la App a la vez
for _ in range(n_clientes):
    # EPSILON-GREEDY: explorar con probabilidad epsilon, explotar en caso contrario
    if np.random.rand() < epsilon:
        banner_elegido = np.random.choice(list(tasas_reales.keys()))
    else:
        max_estimada = max(tasas_estimadas.values())
        mejores_banners = [
            banner for banner, tasa in tasas_estimadas.items() if tasa == max_estimada
        ]
        banner_elegido = np.random.choice(mejores_banners)

    # Registrar que le mostramos este banner al cliente
    conteos_asignacion[banner_elegido] += 1

    # SIMULACIÓN DEL COMPORTAMIENTO DEL CLIENTE: ¿Compra según su tasa real?
    tasa_real_banner = tasas_reales[banner_elegido]
    resultado_compra = np.random.rand() < tasa_real_banner

    # ACTUALIZACIÓN ONLINE DE LA TASA ESTIMADA DEL BANNER ELEGIDO
    if resultado_compra:
        exitos_totales[banner_elegido] += 1

    n = conteos_asignacion[banner_elegido]
    x = 1 if resultado_compra else 0
    tasas_estimadas[banner_elegido] += (x - tasas_estimadas[banner_elegido]) / n

# 4. Desplegar los resultados de la auditoría para el banco
print(f"--- REPORTE DE OPTIMIZACIÓN AUTOMÁTICA (CYBERLUNES) ---")
for banner in tasas_reales.keys():
    porcentaje_trafico = (conteos_asignacion[banner] / n_clientes) * 100
    print(f"{banner}:")
    print(f"  - Clientes asignados: {conteos_asignacion[banner]:,} ({porcentaje_trafico:.1f}% del tráfico)")
    print(f"  - Ventas conseguidas: {exitos_totales[banner]:,}")
print(f"\nTotal de inversiones captadas por el banco: {sum(exitos_totales.values()):,}")
