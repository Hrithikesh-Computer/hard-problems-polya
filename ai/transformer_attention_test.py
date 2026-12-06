from test_support import load_module

module = load_module("transformer", "ai/tiny-transformer-copy-task/solution.py")


def test_transformer_copy_and_attention_mask() -> None:
    batch = module.generate_copy_batch(20, 2, 8, 16, seed=11)
    assert all(len(sequence) == len(target) for sequence, target in batch)
    assert all(sequence == target for sequence, target in batch)

    mask = module.attention_mask(5)
    assert mask[2][1] == 0.0
    assert mask[1][3] == float("-inf")
