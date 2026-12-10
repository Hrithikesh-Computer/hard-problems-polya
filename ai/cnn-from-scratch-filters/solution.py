"""Small, dependency-free 2D image operations for understanding CNNs."""


def _shape(matrix: list[list[float]], name: str) -> tuple[int, int]:
    if not matrix or not matrix[0]:
        raise ValueError(f"{name} must be a non-empty 2D matrix")
    width = len(matrix[0])
    if any(len(row) != width for row in matrix):
        raise ValueError(f"{name} must be rectangular")
    return len(matrix), width


def convolve2d(
    image: list[list[float]], kernel: list[list[float]], stride: int = 1, padding: int = 0
) -> list[list[float]]:
    """Apply a CNN-style cross-correlation with zero padding and valid output windows."""
    height, width = _shape(image, "image")
    kernel_height, kernel_width = _shape(kernel, "kernel")
    if stride <= 0 or padding < 0:
        raise ValueError("stride must be positive and padding non-negative")
    padded_height, padded_width = height + 2 * padding, width + 2 * padding
    if kernel_height > padded_height or kernel_width > padded_width:
        raise ValueError("kernel must fit inside the padded image")

    padded = [[0.0] * padded_width for _ in range(padded_height)]
    for y, row in enumerate(image):
        padded[y + padding][padding : padding + width] = row

    output_height = (padded_height - kernel_height) // stride + 1
    output_width = (padded_width - kernel_width) // stride + 1
    return [
        [
            sum(
                kernel[ky][kx] * padded[y * stride + ky][x * stride + kx]
                for ky in range(kernel_height)
                for kx in range(kernel_width)
            )
            for x in range(output_width)
        ]
        for y in range(output_height)
    ]


def max_pool(image: list[list[float]], size: int = 2, stride: int = 2) -> list[list[float]]:
    """Apply valid max pooling; incomplete windows at the right/bottom are ignored."""
    height, width = _shape(image, "image")
    if size <= 0 or stride <= 0:
        raise ValueError("size and stride must be positive")
    if size > height or size > width:
        raise ValueError("pool size must fit inside the image")
    output_height = (height - size) // stride + 1
    output_width = (width - size) // stride + 1
    return [
        [
            max(image[y * stride + dy][x * stride + dx] for dy in range(size) for dx in range(size))
            for x in range(output_width)
        ]
        for y in range(output_height)
    ]
