import torch
import config.config as config
from torch.utils.data import DataLoader
from torchvision import transforms

device = "cuda" if torch.cuda.is_available() else "cpu"

loss_fn = torch.nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(params=config.model.parameters(), lr=0.01)

# write the accuracy function
def accuracy_fn(y_true, y_pred):
    """
      Calculate the accuracy of the model.
    """
    correct = torch.eq(y_true, y_pred.argmax(dim=1)).sum().item()
    acc = (correct / len(y_pred)) * 100
    return acc

def test_step(model: torch.nn.Module,
              dataloader: torch.utils.data.DataLoader,
              loss_fn: torch.nn.Module,
              accuracy_fn: callable):

    model.train()

    # Initialize the train loss and train accuracy to 0
    train_loss, train_acc = 0, 0

    # Iterate through the batch and then set then send the model to device
    for batch, (X, y) in enumerate(dataloader):

        # Send the X and y to device
        X, y = X.to(device), y.to(device)

        # 1. Do the forward pass
        y_pred = model(X)

        # 2. Calculate the loss and accuracy
        loss = loss_fn(y_pred, y)
        acc = accuracy_fn(y_true=y, y_pred=y_pred)

        # 3. Calculate the optimizer step
        optimizer.zero_grad()

        # 4. Do the backward pass
        loss.backward()

        # 5. Update the parameters and zero the gradients
        optimizer.step()

        train_loss += loss.item()
        train_acc += acc

    train_loss /= len(dataloader)
    train_acc /= len(dataloader)