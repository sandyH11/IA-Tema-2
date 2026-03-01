import tensorflow as tf
import numpy as np

# Datos simulados (FORZANDO float32)
X = tf.constant([[1.0], [2.0], [3.0], [4.0]], dtype=tf.float32)
y = tf.constant([[3.0], [5.0], [7.0], [9.0]], dtype=tf.float32)

# Inicializar variables
W = tf.Variable(tf.random.normal([1,1], dtype=tf.float32))
b = tf.Variable(tf.random.normal([1], dtype=tf.float32))

optimizer = tf.optimizers.SGD(learning_rate=0.01)

for i in range(500):
    with tf.GradientTape() as tape:
        pred = tf.matmul(X, W) + b
        loss = tf.reduce_mean(tf.square(pred - y))
    gradients = tape.gradient(loss, [W, b])
    optimizer.apply_gradients(zip(gradients, [W, b]))

print("Peso aprendido:", W.numpy())
print("Bias aprendido:", b.numpy())