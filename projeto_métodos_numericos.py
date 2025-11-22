

import numpy as np
import matplotlib.pyplot as plt

# Pontos dados
x_pts = np.array([1940, 1950, 1960, 1970, 1980])
y_pts = np.array([0.56, 0.505, 0.396, 0.336, 0.255])

# Centralizar x para polinômio
X_pts = x_pts - 1940

# Obter polinômio de 4º grau nos pontos centralizados
coef = np.polyfit(X_pts, y_pts, 4)

# Criar polinômio
poly = np.poly1d(coef)

# Vetor para plot
x_graf = np.linspace(1940, 1980, 500)
y_graf = poly(x_graf - 1940)  # aplica centralização

# Plot
plt.plot(x_graf, y_graf, label='Lagrange', color='blue')
plt.scatter(x_pts, y_pts, color='red', label='Pontos originais', zorder=5)
plt.scatter(1955, poly(1955-1940), color='green', label='P(1955)', s=100, edgecolors='black')

plt.xlabel('Ano')
plt.ylabel('y')
plt.title('Interpolação Polinomial 4º grau')
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.show()

plt.plot(x_graf, y_graf, label='Diferenças Finitas', color='orange')
plt.scatter(x_pts, y_pts, color='red', label='Pontos originais', zorder=5)
plt.scatter(1955, poly(1955-1940), color='green', label='P(1955)', s=100, edgecolors='black')

plt.xlabel('Ano')
plt.ylabel('y')
plt.title('Interpolação Polinomial 4º grau')
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.show()

# Valor de P(1955)
print("P(1955) =", poly(1955-1940))