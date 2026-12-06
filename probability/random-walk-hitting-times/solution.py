from fractions import Fraction


def hitting_probability(left: int, right: int, start: int, p_right: float) -> float:
    """Solve boundary probabilities for a biased 1D random walk."""
    if p_right == 0.5:
        return (start - left) / (right - left)
    r = (1.0-p_right) / p_right
    if r == 1.0:
        return (start-left)/(right-left)
    return (r ** (start-left)-1.0)/(r ** (right-left)-1.0)


def hitting_time(left: int, right: int, start: int, p_right: float) -> float:
    """Solve the expected absorption time for a bounded biased walk."""
    n = right-left
    s = start-left
    if abs(p_right-0.5) < 1e-12:
        return float(s*(n-s))

    r = (1-p_right)/p_right
    return (
        1.0/(2*p_right-1.0)
        * (s - n*(1-r**s)/(1-r**n))
    )
