import torch
from torch import nn

x = torch.tensor([[1.0, 2.0], [3.0, 4.0]])
print("x @ x:")
print(x @ x)
print("x.mean(dim=0):")
print(x.mean(dim=0))

t = torch.tensor(3.0, requires_grad=True)
y = 2 * t**2 + 5 * t
y.backward()
print("t.grad:", t.grad)

layer = nn.Linear(4, 3)
learnable_parameters = sum(parameter.numel() for parameter in layer.parameters())
print("nn.Linear(4, 3) learnable parameters:", learnable_parameters)
print("Weight shape:", tuple(layer.weight.shape))
