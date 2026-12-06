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
