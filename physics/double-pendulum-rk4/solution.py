import math


def equations(state: tuple[float, float, float, float], gravity: float = 9.81) -> tuple[float, float, float, float]:
    theta1, theta2, omega1, omega2 = state
    sine_delta = math.sin(theta1 - theta2)
    cosine_delta = math.cos(theta1 - theta2)
    denominator = 2 - cosine_delta**2
    first_rhs = -(omega2**2) * sine_delta - 2 * gravity * math.sin(theta1)
    second_rhs = omega1**2 * sine_delta - gravity * math.sin(theta2)
    alpha1 = (first_rhs - cosine_delta * second_rhs) / denominator
    alpha2 = (2 * second_rhs - cosine_delta * first_rhs) / denominator
    return omega1, omega2, alpha1, alpha2


def _add(
    state: tuple[float, float, float, float], derivative: tuple[float, float, float, float], scale: float
) -> tuple[float, float, float, float]:
    return tuple(state[i] + scale * derivative[i] for i in range(4))  # type: ignore[return-value]


def rk4_step(
    state: tuple[float, float, float, float], dt: float, gravity: float = 9.81
) -> tuple[float, float, float, float]:
    k1 = equations(state, gravity)
    k2 = equations(_add(state, k1, dt / 2), gravity)
    k3 = equations(_add(state, k2, dt / 2), gravity)
    k4 = equations(_add(state, k3, dt), gravity)
    return tuple(state[i] + dt * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) / 6 for i in range(4))  # type: ignore[return-value]


def mechanical_energy(state: tuple[float, float, float, float], gravity: float = 9.81) -> float:
    theta1, theta2, omega1, omega2 = state
    delta = theta1 - theta2
    kinetic = omega1**2 + 0.5 * omega2**2 + omega1 * omega2 * math.cos(delta)
    potential = -gravity * (2 * math.cos(theta1) + math.cos(theta2))
    return kinetic + potential
