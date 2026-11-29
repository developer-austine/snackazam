import torch
from config.config import params

loss_fn = torch.CrossEntropyLoss()

optimizer = torch.optim.Adam(params=model.parameters(), lr=0.01)