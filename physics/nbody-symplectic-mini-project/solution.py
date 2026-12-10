from math import sqrt

State = list[list[float]]


def accelerations(masses: list[float], positions: list[list[float]], softening: float = 1e-9) -> list[list[float]]:
    n = len(masses)
    if len(positions) != n or any(len(position) != 2 for position in positions):
        raise ValueError("provide one 2D position for each mass")
    if any(mass < 0 for mass in masses):
        raise ValueError("masses must be non-negative")
    if softening < 0:
        raise ValueError("softening must be non-negative")
    if softening == 0 and any(positions[i] == positions[j] for i in range(n) for j in range(i + 1, n)):
        raise ValueError("coincident positions require positive softening")
    result = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = positions[j][0] - positions[i][0]
            dy = positions[j][1] - positions[i][1]
            dist_sq = dx * dx + dy * dy + softening * softening
            inv_dist_cubed = 1.0 / (dist_sq * sqrt(dist_sq))
            factor_i = masses[j] * inv_dist_cubed
            factor_j = masses[i] * inv_dist_cubed
            result[i][0] += factor_i * dx
            result[i][1] += factor_i * dy
            result[j][0] -= factor_j * dx
            result[j][1] -= factor_j * dy
    return result


def velocity_verlet(
    masses: list[float],
    positions: list[list[float]],
    velocities: list[list[float]],
    dt: float,
    gravitational_constant: float,
) -> None:
    if len(velocities) != len(masses) or any(len(velocity) != 2 for velocity in velocities):
        raise ValueError("provide one 2D velocity for each mass")
    acceleration = accelerations(masses, positions)
    for i in range(len(masses)):
        acceleration[i][0] *= gravitational_constant
        acceleration[i][1] *= gravitational_constant
        velocities[i][0] += 0.5 * dt * acceleration[i][0]
        velocities[i][1] += 0.5 * dt * acceleration[i][1]
        positions[i][0] += dt * velocities[i][0]
        positions[i][1] += dt * velocities[i][1]

    acceleration = accelerations(masses, positions)
    for i in range(len(masses)):
        acceleration[i][0] *= gravitational_constant
        acceleration[i][1] *= gravitational_constant
        velocities[i][0] += 0.5 * dt * acceleration[i][0]
        velocities[i][1] += 0.5 * dt * acceleration[i][1]
