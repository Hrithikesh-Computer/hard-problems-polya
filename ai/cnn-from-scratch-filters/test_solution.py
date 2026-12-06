from test_support import load_module

module = load_module("cnn", "ai/cnn-from-scratch-filters/solution.py")


def test_convolution_and_max_pooling() -> None:
    image = [[1.0] * 5 for _ in range(5)]
    kernel = [[1.0, 0.0, -1.0], [1.0, 0.0, -1.0], [1.0, 0.0, -1.0]]

    output = module.convolve2d(image, kernel, padding=1)
    assert len(output) == 5 and len(output[0]) == 5

    pooled = module.max_pool([[1.0, 3.0], [2.0, 4.0]])
    assert pooled == [[4.0]]
