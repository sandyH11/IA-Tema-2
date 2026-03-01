import spacy

# Se carga el modelo en español previamente instalado
# python -m spacy download es_core_news_sm
nlp = spacy.load("es_core_news_sm")

# Texto a analizar
texto = "OpenAI fue fundada en 2015 en Estados Unidos."

# Se procesa el texto
doc = nlp(texto)

print("Entidades encontradas:")

for ent in doc.ents: 
    print(f"{ent.text} - {ent.label_}")