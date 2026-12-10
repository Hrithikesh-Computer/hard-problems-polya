from test_support import load_module

module = load_module("cnn", "ai/cnn-from-scratch-filters/solution.py")


def test_convolution_and_max_pooling() -> None:
    image = [[1.0] * 5 for _ in range(5)]
    kernel = [[1.0, 0.0, -1.0], [1.0, 0.0, -1.0], [1.0, 0.0, -1.0]]

    output = module.convolve2d(image, kernel, padding=1)
    assert len(output) == 5 and len(output[0]) == 5

    pooled = module.max_pool([[1.0, 3.0], [2.0, 4.0]])
    assert pooled == [[4.0]]


def test_stride_padding_and_incomplete_pool_windows() -> None:
    image = [[1.0, 2.0, 3.0], [4.0, 5.0, 6.0], [7.0, 8.0, 9.0]]
    assert module.convolve2d(image, [[1.0]], stride=2) == [[1.0, 3.0], [7.0, 9.0]]
    assert module.convolve2d([[1.0, 2.0, 3.0]], [[1.0, 2.0]]) == [[5.0, 8.0]]
    assert len(module.convolve2d(image, [[1.0, 1.0], [1.0, 1.0]], padding=1)) == 4
    assert module.max_pool(image) == [[5.0]]


def test_invalid_image_operation_parameters_raise() -> None:
    for operation in (
        lambda: module.convolve2d([[1.0]], [[1.0]], stride=0),
        lambda: module.convolve2d([[1.0]], [[1.0, 2.0]]),
        lambda: module.max_pool([[1.0]], size=2),
    ):
        try:
            operation()
        except ValueError:
            pass
        else:
            raise AssertionError("invalid operation was accepted")
