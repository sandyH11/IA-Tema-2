from sklearn.linear_model import LinearRegression
import numpy as np

# Datos simulados
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([2, 4, 6, 8, 10])

# Crear modelo
modelo = LinearRegression()
modelo.fit(X, y)

# Predicción
prediccion = modelo.predict([[6]])

print("Predicción para 6:", prediccion[0])
print("Coeficiente:", modelo.coef_[0])