State = tuple[float, float, float]


def lorenz(state: State, sigma: float, rho: float, beta: float) -> State:
    x, y, z = state
    return sigma * (y - x), x * (rho - z) - y, x * y - beta * z


def _add(state: State, derivative: State, scale: float) -> State:
    return (
        state[0] + scale * derivative[0],
        state[1] + scale * derivative[1],
        state[2] + scale * derivative[2],
    )


def rk4_step(state: State, dt: float, sigma: float, rho: float, beta: float) -> State:
    k1 = lorenz(state, sigma, rho, beta)
    k2 = lorenz(_add(state, k1, dt / 2), sigma, rho, beta)
    k3 = lorenz(_add(state, k2, dt / 2), sigma, rho, beta)
    k4 = lorenz(_add(state, k3, dt), sigma, rho, beta)
    return (
        state[0] + dt * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6,
        state[1] + dt * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6,
        state[2] + dt * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2]) / 6,
    )
