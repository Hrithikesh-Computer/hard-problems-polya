import pytest

from test_support import load_module

module = load_module("transformer_copy", "ai/tiny-transformer-copy-task/solution.py")


def test_scaled_attention_and_causal_mask() -> None:
    query = [1.0, 0.0, 0.0]
    keys = [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [1.0, 0.0, 0.0]]
    values = [[3.0], [7.0], [11.0]]

    output = module.scaled_dot_product_attention(query, keys, values)
    assert len(output) == 1

    mask = module.attention_mask(4)
    assert all(mask[i][j] == 0.0 for i in range(4) for j in range(i + 1))
    assert all(mask[i][j] == float("-inf") for i in range(4) for j in range(i + 1, 4))


def test_attention_rejects_shape_mismatches() -> None:
    with pytest.raises(ValueError):
        module.scaled_dot_product_attention([1.0], [[1.0, 2.0]], [[3.0]])
    with pytest.raises(ValueError):
        module.scaled_dot_product_attention([1.0], [[1.0]], [])


def test_attention_rejects_nonfinite_softmax_scores() -> None:
    with pytest.raises(ValueError):
        module.softmax([float("inf"), 0.0])
    with pytest.raises(ValueError):
        module.scaled_dot_product_attention(
            [1e308, 1e308],
            [[1e308, 1e308]],
            [[1.0]],
        )
