def brute_xor(points: list[list[int]]) -> list[int]:
    """Truth-table lookup baseline for the four XOR inputs."""
    truth = {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}
    return [truth[(point[0], point[1])] for point in points]
