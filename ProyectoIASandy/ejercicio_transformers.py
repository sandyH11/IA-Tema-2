from transformers import pipeline

# Definir la ruta donde tienes el modelo local
ruta_modelo = r"C:\IA\ProyectoIA\modelos\sentiment"

# Crear el pipeline usando esa ruta
analizador = pipeline(
    "sentiment-analysis",
    model=ruta_modelo,
    tokenizer=ruta_modelo
)

texto = "This artificial intelligence project is amazing"
resultado = analizador(texto)

for res in resultado:
    etiqueta = "Positivo" if res['label'] == "POSITIVE" else "Negativo"
    print(f"Texto: '{texto}'\nSentimiento: {etiqueta}\nConfianza: {res['score']:.2f}")