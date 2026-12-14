import math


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
    n = right - left
    s = start - left
    log_r = math.log1p(-p_right) - math.log(p_right)
    if abs(log_r) * n < 1e-8:
        return (start - left) / (right - left)
    if log_r > 0.0:
        return -math.expm1((s - n) * log_r) / -math.expm1(-n * log_r)
    return math.exp(s * log_r) * -math.expm1((n - s) * log_r) / -math.expm1(n * log_r)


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
    log_r = math.log1p(-p_right) - math.log(p_right)
    if abs(log_r) * n < 1e-8:
        return float(s * (n - s))

    if log_r > 0.0:
        ratio = math.exp((s - n) * log_r) * -math.expm1(-s * log_r) / -math.expm1(-n * log_r)
    else:
        ratio = math.expm1(s * log_r) / math.expm1(n * log_r)
    return (s - n * ratio) / (1.0 - 2.0 * p_right)


def _validate_walk(left: int, right: int, start: int, p_right: float) -> None:
    if left >= right:
        raise ValueError("left boundary must be less than right boundary")
    if not left <= start <= right:
        raise ValueError("start must lie between the absorbing boundaries")
    if not math.isfinite(p_right) or not 0 <= p_right <= 1:
        raise ValueError("p_right must be finite and between 0 and 1")
