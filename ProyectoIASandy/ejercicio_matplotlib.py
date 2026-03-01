import matplotlib.pyplot as plt  # Librería para crear gráficas
import numpy as np               # Librería para cálculos matemáticos y arreglos numéricos

# Crear un arreglo con los años del 1 al 10
años = np.arange(1, 11)

# Modelo de crecimiento exponencial:
# Se parte de una población inicial de 1000
# y crece con una tasa del 20% anual (0.2)
poblacion = 1000 * np.exp(0.2 * años)

# Graficar los datos (eje X: años, eje Y: población)
plt.plot(años, poblacion)

# Título y etiquetas para identificar la gráfica
plt.title("Crecimiento Exponencial Simulado")
plt.xlabel("Años")
plt.ylabel("Población")

# Agrega una cuadrícula para facilitar la lectura
plt.grid()

# Muestra la gráfica en pantalla
plt.show()