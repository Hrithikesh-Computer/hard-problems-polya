import math


def equations(state: tuple[float, float, float, float], gravity: float = 9.81) -> tuple[float, float, float, float]:
    theta1, theta2, omega1, omega2 = state
    delta = theta1 - theta2
    denominator = 2 - math.cos(delta) ** 2
    alpha1 = (
        -omega1 * omega1 * math.sin(2 * delta)
        - 2 * omega2 * omega2 * math.sin(delta)
        - 2 * gravity * math.sin(theta1)
        - gravity * math.sin(theta1 - 2 * theta2)
    ) / denominator
    alpha2 = (
        4 * omega1 * omega1 * math.sin(delta)
        + omega2 * omega2 * math.sin(2 * delta)
        + 2 * gravity * (math.sin(theta1) * math.cos(delta) - math.sin(theta2))
    ) / denominator
    return omega1, omega2, alpha1, alpha2


def _add(
    state: tuple[float, float, float, float], derivative: tuple[float, float, float, float], scale: float
) -> tuple[float, float, float, float]:
    return tuple(state[i] + scale * derivative[i] for i in range(4))  # type: ignore[return-value]


def rk4_step(state: tuple[float, float, float, float], dt: float) -> tuple[float, float, float, float]:
    k1 = equations(state)
    k2 = equations(_add(state, k1, dt / 2))
    k3 = equations(_add(state, k2, dt / 2))
    k4 = equations(_add(state, k3, dt))
    return tuple(state[i] + dt * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) / 6 for i in range(4))  # type: ignore[return-value]
