import numpy as np
import matplotlib.pyplot as plt

# 1. Configurar una semilla para que a todos nos genere el mismo resultado
np.random.seed(42)

# 2. Definir los parámetros Beta de cada grupo (Paso 2 del ejercicio)
alpha_A, beta_A = 41, 961
alpha_B, beta_B = 56, 946

# 3. Definir la cantidad de simulaciones (Monte Carlo)
N = 100000

# 4. Generar las muestras aleatorias basándose en las distribuciones
muestras_A = np.random.beta(alpha_A, beta_A, N)
muestras_B = np.random.beta(alpha_B, beta_B, N)

# 5. Contar cuántas veces el valor simulado de B fue mayor al de A
victorias_B = np.sum(muestras_B > muestras_A)

# 6. Calcular y mostrar el porcentaje final de probabilidad
probabilidad = (victorias_B / N) * 100

print(f"Veces que el Simulador Dinámico (Grupo B) ganó: {victorias_B} de {N}")
print(f"Probabilidad de que el Grupo B sea mejor: {probabilidad:.2f}%")

#7. Generar una gráfica
plt.figure(figsize=(10, 6))

# Dibujar los histogramas 
plt.hist(muestras_A * 100, bins=50, alpha=0.6, label='Grupo A (Actual)', color='#1f77b4')
plt.hist(muestras_B * 100, bins=50, alpha=0.6, label='Grupo B (Simulador)', color='#ff7f0e')

plt.title('Distribución de Tasas de Conversión Simuladas (Monte Carlo)', fontsize=14, fontweight='bold')
plt.xlabel('Tasa de Conversión Simulada (%)', fontsize=12)
plt.ylabel('Frecuencia (Cantidad de Escenarios)', fontsize=12)

texto_resultado = f"Probabilidad P(B > A) = {probabilidad:.2f}%\nGrupo A (Media) = 4.09%\nGrupo B (Media) = 5.59%"
plt.text(6.2, 5000, texto_resultado, fontsize=11, bbox=dict(facecolor='white', alpha=0.8, edgecolor='gray'))

plt.legend(loc='upper right', fontsize=11)
plt.grid(axis='y', linestyle='--', alpha=0.5)

# Guardar la gráfica en archivo
plt.savefig('simulacion_monte_carlo.png', dpi=300, bbox_inches='tight')
plt.show()