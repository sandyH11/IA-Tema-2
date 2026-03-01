import nltk
from nltk.tokenize import word_tokenize
from nltk.probability import FreqDist

# Se descarga el recurso necesario (solo la primera vez)
nltk.download('punkt')

# Texto a analizar
texto = "La inteligencia artificial aprende de datos y mejora con experiencia."

# Se convierte a minúsculas y se divide en palabras
tokens = word_tokenize(texto.lower())

# Se calcula la frecuencia de cada palabra
frecuencia = FreqDist(tokens)

# Se muestran los resultados en español
print("Palabras identificadas:", tokens)
print("Frecuencia de cada palabra:")

for palabra, cantidad in frecuencia.items():
    print(f"La palabra '{palabra}' aparece {cantidad} vez/veces")