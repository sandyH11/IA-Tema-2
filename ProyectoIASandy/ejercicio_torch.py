import torch
import torch.nn as nn
import torch.optim as optim

# Datos
X = torch.tensor([[1.0], [2.0], [3.0], [4.0]])
y = torch.tensor([[2.0], [4.0], [6.0], [8.0]])

# Modelo
modelo = nn.Linear(1,1)

criterio = nn.MSELoss()
optimizador = optim.SGD(modelo.parameters(), lr=0.01)

# Entrenamiento
for epoch in range(500):
    pred = modelo(X)
    loss = criterio(pred, y)

    optimizador.zero_grad()
    loss.backward()
    optimizador.step()

print("Peso aprendido:", modelo.weight.item())
print("Bias aprendido:", modelo.bias.item())