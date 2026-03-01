from tensorflow import keras # type: ignore
import numpy as np

# Datos simulados
X = np.array([[1], [2], [3], [4]])
y = np.array([2, 4, 6, 8])

# Modelo secuencial
modelo = keras.Sequential([
    keras.layers.Dense(1, input_shape=[1])
])

modelo.compile(optimizer='sgd', loss='mse')

modelo.fit(X, y, epochs=200, verbose=0)

pred = modelo.predict(np.array([[5]], dtype=np.float32))

print("Predicción para 5:", pred[0][0])