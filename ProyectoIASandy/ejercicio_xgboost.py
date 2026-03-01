import xgboost as xgb
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# Generar datos sintéticos
X, y = make_classification(n_samples=200, n_features=5, random_state=42)

# Dividir datos
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)

# Crear modelo
modelo = xgb.XGBClassifier(use_label_encoder=False, eval_metric='logloss')
modelo.fit(X_train, y_train)

# Predicciones
pred = modelo.predict(X_test)

print("Precisión:", accuracy_score(y_test, pred))

# Mostrar importancia de variables
xgb.plot_importance(modelo)
plt.show()