import numpy as np

# Simular 1000 lecturas de temperatura (media 25°, desviación 2)
temperaturas = np.random.normal(25, 2, 1000)

# Calcular media y desviación estándar
media = np.mean(temperaturas)
desviacion = np.std(temperaturas)

# Detectar valores anómalos (más de 2 desviaciones)
anomalias = temperaturas[np.abs(temperaturas - media) > 2 * desviacion]

print("Media:", round(media, 2))
print("Desviación estándar:", round(desviacion, 2))
print("Cantidad de anomalías detectadas:", len(anomalias))