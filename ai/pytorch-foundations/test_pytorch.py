import pytest

try:
    import torch
except ImportError as exc:
    pytest.skip(f"PyTorch unavailable in this environment: {exc}", allow_module_level=True)

from test_support import load_module

models = load_module("pytorch_models", "ai/pytorch-foundations/models.py")
training = load_module("pytorch_training", "ai/pytorch-foundations/training.py")


def test_models_import() -> None:
    assert models.MLP(2, 8, 2)(torch.zeros(3, 2)).shape == (3, 2)
    assert models.TinyCNN()(torch.zeros(2, 1, 28, 28)).shape == (2, 10)
    training.seed_everything(0)
