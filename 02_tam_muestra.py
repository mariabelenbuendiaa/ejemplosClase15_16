import statsmodels.api as sm
import statsmodels.stats.power as power
import math

# 1. Definir los parámetros del negocio bancario
conversion_actual = 0.10  
conversion_esperada = 0.11  
alfa = 0.05  
potencia = 0.80  

# 2. Calcular el tamaño del efecto (Cohen's h) para proporciones
efecto_h = sm.stats.proportion_effectsize(conversion_esperada, conversion_actual)
print(f"Tamaño del efecto (h de Cohen): {efecto_h:.4f}")

# 3. Inicializar el analizador de potencia para pruebas Z de proporciones
analizador = power.NormalIndPower()

# 4. Calcular el tamaño de muestra necesario por cada grupo
muestra_por_grupo = analizador.solve_power(
    effect_size=efecto_h, alpha=alfa, power=potencia, ratio=1.0, alternative="two-sided"
)

# 5. Resultados
muestra_final = math.ceil(muestra_por_grupo)
print(f"--- RESULTADO DEL CÁLCULO DE MUESTRA ---")
print(f"Tamaño de muestra requerido POR GRUPO: {muestra_final:,} clientes")
print(f"Tamaño de muestra TOTAL para el experimento: {muestra_final * 2:,} clientes")