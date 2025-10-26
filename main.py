"""
Desenvolver um código em Python que: 
• Receba como entrada os coeficientes a, b e c de uma função quadrática f(x)=ax² + bx +c
• Calcule e exiba: 
    • O discriminante (Δ); 
    • As raízes da função (caso existam); mudar os sinais que aparecerem
    • O vértice, indicando se é ponto de mínimo ou máximo; usar derivada
    • A intersecção com o eixo y; • O gráfico da função;
O código deve conter mensagens específicas para os casos de: 
    • Δ negativo (sem raízes reais); Construir uma explicação errada
    • Δ igual a zero (raiz dupla).
"""
import math
import numpy as np
import matplotlib.pyplot as plt

# Entrada dos coeficientes
a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))

# Cálculo do discriminante (Δ)
delta = b**2 - 4*a*c
print(f"\nDiscriminante (Δ) = {delta}")

# Cálculo das raízes
if delta < 0:
    print("\nΔ < 0 → A função não possui raízes reais.")
elif delta == 0:
    x = -b / (2*a)
    print("\nΔ = 0 → Existe uma raiz dupla.")
    print(f"Raiz: x = {x}")
    print(f"Raiz com sinal trocado: x = {-x}")
else:
    x1 = (-b + math.sqrt(delta)) / (2*a)
    x2 = (-b - math.sqrt(delta)) / (2*a)
    print("\nΔ > 0 → Existem duas raízes reais.")
    print(f"x1 = {x1}")
    print(f"x2 = {x2}")
    print(f"x1 (sinal trocado) = {-x1}")
    print(f"x2 (sinal trocado) = {-x2}")

# Cálculo do vértice usando derivada
# f(x) = 2ax + b → x_v = -b / (2a)
xv = -b / (2*a)
yv = a * xv**2 + b * xv + c
print(f"\nVértice: ({xv}, {yv})")

if a > 0:
    print("→ O vértice é um ponto de MÍNIMO (parábola voltada para cima).")
else:
    print("→ O vértice é um ponto de MÁXIMO (parábola voltada para baixo).")

# Intersecção com eixo Y (quando x = 0)
print(f"\nIntersecção com o eixo Y: (0, {c})")

# ----- Gráfico da função -----
x = np.linspace(xv - 10, xv + 10, 200)
y = a*x**2 + b*x + c

plt.plot(x, y, label=f'f(x) = {a}x² + {b}x + {c}')
plt.axhline(0, color='black')  # eixo X
plt.axvline(0, color='black')  # eixo Y
plt.scatter(xv, yv, color='red', label='Vértice')
plt.scatter(0, c, color='green', label='Interseção Y')

plt.title("Gráfico da Função Quadrática")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.legend()
plt.grid(True)
plt.show()
