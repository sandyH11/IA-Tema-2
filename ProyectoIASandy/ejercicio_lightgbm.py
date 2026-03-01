import lightgbm as lgb
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
import numpy as np

# Se generan datos de regresión simulados
X, y = make_regression(n_samples=200, n_features=4, noise=0.1)

# Se dividen los datos en entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)

# Se crea el modelo de regresión LightGBM
modelo = lgb.LGBMRegressor()

# Se entrena el modelo
modelo.fit(X_train, y_train)

# Se realizan predicciones
pred = modelo.predict(X_test)

# Se calcula el error cuadrático medio
print("Error cuadrático medio:", mean_squared_error(y_test, pred))