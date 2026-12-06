def convolve2d(
    image: list[list[float]], kernel: list[list[float]], stride: int = 1, padding: int = 0
) -> list[list[float]]:
    height, width = len(image), len(image[0])
    kernel_height, kernel_width = len(kernel), len(kernel[0])
    padded = [[0.0] * (width + 2 * padding) for _ in range(height + 2 * padding)]
    for y in range(height):
        for x in range(width):
            padded[y + padding][x + padding] = image[y][x]

    output_height = (height + 2 * padding - kernel_height) // stride + 1
    output_width = (width + 2 * padding - kernel_width) // stride + 1
    output = [[0.0] * output_width for _ in range(output_height)]
    for y in range(output_height):
        for x in range(output_width):
            output[y][x] = sum(
                kernel[ky][kx] * padded[y * stride + ky][x * stride + kx]
                for ky in range(kernel_height)
                for kx in range(kernel_width)
            )
    return output


def max_pool(image: list[list[float]], size: int = 2, stride: int = 2) -> list[list[float]]:
    height = (len(image) - size) // stride + 1
    width = (len(image[0]) - size) // stride + 1
    output = [[0.0] * width for _ in range(height)]
    for y in range(height):
        for x in range(width):
            output[y][x] = max(image[y * stride + dy][x * stride + dx] for dy in range(size) for dx in range(size))
    return output
