def hitting_probability(left: int, right: int, start: int, p_right: float) -> float:
    """Solve boundary probabilities for a biased 1D random walk."""
    _validate_walk(left, right, start, p_right)
    if start == left:
        return 0.0
    if start == right:
        return 1.0
    if p_right == 0:
        return 1.0
    if p_right == 1:
        return 0.0
    if abs(p_right - 0.5) < 1e-12:
        return (start - left) / (right - left)
    r = (1.0 - p_right) / p_right
    if r == 1.0:
        return (start - left) / (right - left)
    return (r ** (start - left) - 1.0) / (r ** (right - left) - 1.0)


def hitting_time(left: int, right: int, start: int, p_right: float) -> float:
    """Solve the expected absorption time for a bounded biased walk."""
    _validate_walk(left, right, start, p_right)
    if start == left or start == right:
        return 0.0
    if p_right == 0:
        return float(start - left)
    if p_right == 1:
        return float(right - start)
    n = right - left
    s = start - left
    if abs(p_right - 0.5) < 1e-12:
        return float(s * (n - s))

    r = (1 - p_right) / p_right
    return 1.0 / (2 * p_right - 1.0) * (s - n * (1 - r**s) / (1 - r**n))


def _validate_walk(left: int, right: int, start: int, p_right: float) -> None:
    if left >= right:
        raise ValueError("left boundary must be less than right boundary")
    if not left <= start <= right:
        raise ValueError("start must lie between the absorbing boundaries")
    if not 0 <= p_right <= 1:
        raise ValueError("p_right must be between 0 and 1")
