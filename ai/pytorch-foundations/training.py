import random
from dataclasses import dataclass
from typing import Callable, Iterable

import numpy as np
import torch


@dataclass
class ExperimentConfig:
    seed: int = 0
    epochs: int = 10
    learning_rate: float = 1e-3
    batch_size: int = 32


def seed_everything(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False


def select_device() -> torch.device:
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")


def train_model(
    model: torch.nn.Module,
    train_loader: Iterable,
    epochs: int,
    learning_rate: float,
    loss_function: Callable,
    optimizer_factory: Callable | None = None,
) -> list[float]:
    device = select_device()
    model.to(device)
    optimizer = (
        optimizer_factory(model.parameters(), lr=learning_rate)
        if optimizer_factory
        else torch.optim.Adam(model.parameters(), lr=learning_rate)
    )
    losses = []

    for _ in range(epochs):
        model.train()
        total_loss = 0.0
        for batch in train_loader:
            inputs, targets = batch
            inputs = inputs.to(device)
            targets = targets.to(device)
            optimizer.zero_grad(set_to_none=True)
            predictions = model(inputs)
            loss = loss_function(predictions, targets)
            if not torch.isfinite(loss):
                raise RuntimeError("non-finite training loss")
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 5.0)
            optimizer.step()
            total_loss += float(loss.detach().cpu())
        losses.append(total_loss / max(len(train_loader), 1))
    return losses
