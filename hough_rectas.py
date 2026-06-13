import numpy as np
import matplotlib.pyplot as plt

# Crear una imagen binaria de 100x100 píxeles
imagen = np.zeros((100, 100))

# Dibujar una recta simple
for x in range(20, 80):
    y = x
    imagen[y, x] = 1

# Definir los valores posibles de theta
thetas = np.deg2rad(np.arange(-90, 90))

# Calcular el valor máximo posible de rho
alto, ancho = imagen.shape
diagonal = int(np.sqrt(alto**2 + ancho**2))
rhos = np.arange(-diagonal, diagonal)

# Crear la matriz acumuladora
acumulador = np.zeros((len(rhos), len(thetas)))

# Obtener los puntos activos de la imagen
puntos_y, puntos_x = np.nonzero(imagen)

# Aplicar la Transformada de Hough
for i in range(len(puntos_x)):
    x = puntos_x[i]
    y = puntos_y[i]

    for j in range(len(thetas)):
        theta = thetas[j]
        rho = int(x * np.cos(theta) + y * np.sin(theta))
        indice_rho = rho + diagonal
        acumulador[indice_rho, j] += 1

# Buscar el punto con mayor cantidad de votos
indice_maximo = np.argmax(acumulador)
rho_indice, theta_indice = np.unravel_index(indice_maximo, acumulador.shape)

rho_detectado = rhos[rho_indice]
theta_detectado = thetas[theta_indice]

print("Recta detectada:")
print("Rho:", rho_detectado)
print("Theta en grados:", np.rad2deg(theta_detectado))

# Mostrar la imagen original
plt.imshow(imagen, cmap="gray")
plt.title("Imagen binaria con una recta")
plt.show()

# Mostrar el acumulador de Hough
plt.imshow(acumulador, cmap="hot", aspect="auto")
plt.title("Espacio acumulador de Hough")
plt.xlabel("Theta")
plt.ylabel("Rho")
plt.show()