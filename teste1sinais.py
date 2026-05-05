import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
from scipy.integrate import odeint

# 1. Justificativa via Polos (Estabilidade)
num_G = [2]
den_G = [1, 4, 3]
sistema = signal.TransferFunction(num_G, den_G)
print(f"Polos do sistema de transferência: {sistema.poles}")
# Como ambos os polos são negativos (-1 e -3), o sistema é estável.

# 2. Justificativa via Simulação (Comportamento superamortecido)
# Definindo a EDO: y'' + 4y' + 3y = 2r(t)
# Transformando em sistema de 1ª ordem: x1 = y, x2 = y'
# x1' = x2
# x2' = -3x1 - 4x2 + 2r(t)
def modelo(x, t):
    x1, x2 = x
    r = 1.0 if t >= 0 else 0.0 # Entrada r(t) = 1
    dx1dt = x2
    dx2dt = -3*x1 - 4*x2 + 2*r
    return [dx1dt, dx2dt]

# Condições iniciais: y(0) = 1, y'(0) = 0
x0 = [1.0, 0.0]

# Vetor de tempo
t = np.linspace(0, 10, 500)

# Resolvendo a EDO
solucao = odeint(modelo, x0, t)
y = solucao[:, 0]

# Plotando o resultado
plt.figure(figsize=(8, 5))
plt.plot(t, y, 'b-', linewidth=2, label='Resposta y(t)')
plt.axhline(y=2/3, color='r', linestyle='--', label='Regime Permanente (y = 2/3)')
plt.title('Resposta Dinâmica do Sistema (Superamortecido)')
plt.xlabel('Tempo (t)')
plt.ylabel('Amplitude y(t)')
plt.grid(True)
plt.legend()
plt.show()