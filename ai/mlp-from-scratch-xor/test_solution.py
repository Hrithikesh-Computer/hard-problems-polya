import pytest

from test_support import load_module

module = load_module("mlp_solution", "ai/mlp-from-scratch-xor/solution.py")


def test_mlp_hidden_representation_is_bounded() -> None:
    weights1 = [[1.0, -1.0], [1.0, -1.0]]
    bias1 = [-0.5, -0.5]
    weights2 = [1.0, 1.0]
    bias2 = -0.5

    for point in [[0, 0], [0, 1], [1, 0], [1, 1]]:
        forward_output, _ = module.forward(point, weights1, bias1, weights2, bias2)
        assert -1.0 <= forward_output <= 1.0


def test_mlp_training_rejects_invalid_hyperparameters() -> None:
    with pytest.raises(ValueError):
        module.train_xor(hidden_size=0)
    with pytest.raises(ValueError):
        module.train_xor(epochs=0)
