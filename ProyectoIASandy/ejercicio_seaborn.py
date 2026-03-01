import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Generar datos simulados
np.random.seed(0)
datos = pd.DataFrame({
    "Horas_estudio": np.random.normal(5, 2, 100),
    "Calificacion": np.random.normal(70, 10, 100)
})

# Crear gráfica de dispersión con línea de tendencia
sns.regplot(x="Horas_estudio", y="Calificacion", data=datos)

plt.title("Relación entre horas de estudio y calificación")
plt.show()