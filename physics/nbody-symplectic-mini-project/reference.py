import math


def accelerations(
    masses: list[float], positions: list[list[float]], gravitational_constant: float, softening: float = 1e-9
) -> list[list[float]]:
    n = len(masses)
    result = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = positions[j][0] - positions[i][0]
            dy = positions[j][1] - positions[i][1]
            distance_sq = dx * dx + dy * dy + softening * softening
            inverse_cube = 1.0 / (distance_sq * math.sqrt(distance_sq))
            result[i][0] += gravitational_constant * masses[j] * dx * inverse_cube
            result[i][1] += gravitational_constant * masses[j] * dy * inverse_cube
            result[j][0] -= gravitational_constant * masses[i] * dx * inverse_cube
            result[j][1] -= gravitational_constant * masses[i] * dy * inverse_cube
    return result


def rk4_nbody_reference(
    masses: list[float],
    positions: list[list[float]],
    velocities: list[list[float]],
    dt: float,
    gravitational_constant: float,
) -> None:
    n = len(masses)

    k1v = velocities
    k1a = accelerations(masses, positions, gravitational_constant)

    k2p = [[positions[i][0] + dt * k1v[i][0] / 2, positions[i][1] + dt * k1v[i][1] / 2] for i in range(n)]
    k2v = [[velocities[i][0] + dt * k1a[i][0] / 2, velocities[i][1] + dt * k1a[i][1] / 2] for i in range(n)]
    k2a = accelerations(masses, k2p, gravitational_constant)

    k3p = [[positions[i][0] + dt * k2v[i][0] / 2, positions[i][1] + dt * k2v[i][1] / 2] for i in range(n)]
    k3v = [[velocities[i][0] + dt * k2a[i][0] / 2, velocities[i][1] + dt * k2a[i][1] / 2] for i in range(n)]
    k3a = accelerations(masses, k3p, gravitational_constant)

    k4p = [[positions[i][0] + dt * k3v[i][0], positions[i][1] + dt * k3v[i][1]] for i in range(n)]
    k4v = [[velocities[i][0] + dt * k3a[i][0], velocities[i][1] + dt * k3a[i][1]] for i in range(n)]
    k4a = accelerations(masses, k4p, gravitational_constant)

    for i in range(n):
        positions[i][0] += dt * (k1v[i][0] + 2 * k2v[i][0] + 2 * k3v[i][0] + k4v[i][0]) / 6
        positions[i][1] += dt * (k1v[i][1] + 2 * k2v[i][1] + 2 * k3v[i][1] + k4v[i][1]) / 6
        velocities[i][0] += dt * (k1a[i][0] + 2 * k2a[i][0] + 2 * k3a[i][0] + k4a[i][0]) / 6
        velocities[i][1] += dt * (k1a[i][1] + 2 * k2a[i][1] + 2 * k3a[i][1] + k4a[i][1]) / 6
