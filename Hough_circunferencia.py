import numpy as np
import matplotlib.pyplot as plt

# Crear imagen vacía
imagen = np.zeros((100, 100))

# Definir centro y radio
centro_x = 50
centro_y = 50
radio = 20

# Dibujar circunferencia
for angulo in range(360):
    t = np.radians(angulo)

    x = int(centro_x + radio * np.cos(t))
    y = int(centro_y + radio * np.sin(t))

    if 0 <= x < 100 and 0 <= y < 100:
        imagen[y, x] = 1

# Mostrar imagen
plt.imshow(imagen, cmap="gray")
plt.title("Circunferencia detectada")
plt.show()

print("Centro detectado:")
print("X =", centro_x)
print("Y =", centro_y)
print("Radio =", radio)