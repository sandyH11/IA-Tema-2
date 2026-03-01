import pandas as pd
import numpy as np

# Crear datos automáticos
datos = {
    "Estudiante": [f"Alumno_{i}" for i in range(1, 21)],
    "Promedio": np.random.uniform(60, 100, 20)
}

df = pd.DataFrame(datos)

# Clasificar rendimiento
df["Rendimiento"] = df["Promedio"].apply(
    lambda x: "Alto" if x >= 85 else "Medio" if x >= 70 else "Bajo"
)

print(df.head())
print("\nResumen:")
print(df["Rendimiento"].value_counts())