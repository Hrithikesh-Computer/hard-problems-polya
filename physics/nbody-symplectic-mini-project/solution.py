from math import isfinite, sqrt

State = list[list[float]]


def _validate_particles(masses: list[float], positions: list[list[float]], softening: float) -> None:
    if len(positions) != len(masses) or any(len(position) != 2 for position in positions):
        raise ValueError("provide one 2D position for each mass")
    if any(not isfinite(mass) or mass < 0 for mass in masses):
        raise ValueError("masses must be finite and non-negative")
    if any(not isfinite(coordinate) for position in positions for coordinate in position):
        raise ValueError("positions must be finite")
    if not isfinite(softening) or softening < 0:
        raise ValueError("softening must be finite and non-negative")
    if softening == 0 and any(
        positions[i] == positions[j] for i in range(len(masses)) for j in range(i + 1, len(masses))
    ):
        raise ValueError("coincident positions require positive softening")


def accelerations(masses: list[float], positions: list[list[float]], softening: float = 1e-9) -> list[list[float]]:
    n = len(masses)
    _validate_particles(masses, positions, softening)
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
    softening: float = 1e-9,
) -> None:
    if len(velocities) != len(masses) or any(len(velocity) != 2 for velocity in velocities):
        raise ValueError("provide one 2D velocity for each mass")
    if any(not isfinite(component) for velocity in velocities for component in velocity):
        raise ValueError("velocities must be finite")
    if not isfinite(dt) or not isfinite(gravitational_constant) or gravitational_constant < 0:
        raise ValueError("dt must be finite and gravitational_constant finite and non-negative")
    acceleration = accelerations(masses, positions, softening)
    for i in range(len(masses)):
        acceleration[i][0] *= gravitational_constant
        acceleration[i][1] *= gravitational_constant
        velocities[i][0] += 0.5 * dt * acceleration[i][0]
        velocities[i][1] += 0.5 * dt * acceleration[i][1]
        positions[i][0] += dt * velocities[i][0]
        positions[i][1] += dt * velocities[i][1]

    acceleration = accelerations(masses, positions, softening)
    for i in range(len(masses)):
        acceleration[i][0] *= gravitational_constant
        acceleration[i][1] *= gravitational_constant
        velocities[i][0] += 0.5 * dt * acceleration[i][0]
        velocities[i][1] += 0.5 * dt * acceleration[i][1]


def mechanical_energy(
    masses: list[float],
    positions: list[list[float]],
    velocities: list[list[float]],
    gravitational_constant: float,
    softening: float = 1e-9,
) -> float:
    _validate_particles(masses, positions, softening)
    if len(velocities) != len(masses) or any(len(velocity) != 2 for velocity in velocities):
        raise ValueError("provide one 2D velocity for each mass")
    if any(not isfinite(component) for velocity in velocities for component in velocity):
        raise ValueError("velocities must be finite")
    if not isfinite(gravitational_constant) or gravitational_constant < 0:
        raise ValueError("gravitational_constant must be finite and non-negative")

    kinetic = sum(0.5 * mass * (velocity[0] ** 2 + velocity[1] ** 2) for mass, velocity in zip(masses, velocities))
    potential = 0.0
    for i in range(len(masses)):
        for j in range(i + 1, len(masses)):
            dx = positions[j][0] - positions[i][0]
            dy = positions[j][1] - positions[i][1]
            distance = sqrt(dx * dx + dy * dy + softening * softening)
            potential -= gravitational_constant * masses[i] * masses[j] / distance
    return kinetic + potential
