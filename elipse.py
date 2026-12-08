import numpy as np
import matplotlib.pyplot as plt

# Parámetros de la elipse
h = 2   # coordenada x del centro
k = 1   # coordenada y del centro
a = 5   # semieje mayor (SIEMPRE el número más grande)
b = 3   # semieje menor (el número más pequeño)
orientacion = "horizontal"   # cambiar a "vertical"

# Distancia del centro a cada foco
c = np.sqrt(a**2 - b**2)

# Dirección de cada eje
if orientacion == "horizontal":      # a² va debajo de x
    ax, ay, bx, by = 1, 0, 0, 1
else:                                # a² va debajo de y
    ax, ay, bx, by = 0, 1, 1, 0

# Puntos de la elipse
t = np.linspace(0, 2*np.pi, 400)
x = h + a*np.cos(t)*ax + b*np.sin(t)*bx
y = k + a*np.cos(t)*ay + b*np.sin(t)*by

# Gráfica
plt.figure(figsize=(8, 8))
plt.plot(x, y, label="Elipse")
plt.plot(h, k, "ko", label="Centro")

# Líneas que muestran a y b
plt.plot([h, h + a*ax], [k, k + a*ay], "r", label=f"a = {a} (semieje mayor)")
plt.plot([h, h + b*bx], [k, k + b*by], "g", label=f"b = {b} (semieje menor)")

# Focos, vértices y covértices
plt.plot([h - c*ax, h + c*ax], [k - c*ay, k + c*ay], "ro", label="Focos")
plt.plot([h - a*ax, h + a*ax], [k - a*ay, k + a*ay], "gs", label="Vértices")
plt.plot([h - b*bx, h + b*bx], [k - b*by, k + b*by], "m^", label="Covértices")

plt.axis("equal")
plt.grid(True)
plt.title(f"Elipse {orientacion}")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.show()
