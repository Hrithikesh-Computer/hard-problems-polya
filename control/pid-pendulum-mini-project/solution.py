def pid_control(
    error: float, integral: float, derivative: float, kp: float, ki: float, kd: float, force_limit: float
) -> float:
    if force_limit < 0:
        raise ValueError("force_limit must be non-negative")
    force = kp * error + ki * integral + kd * derivative
    return max(-force_limit, min(force_limit, force))


def simulate_pid(
    theta0: float, omega0: float, dt: float, steps: int, kp: float, ki: float, kd: float, force_limit: float
) -> list[tuple[float, float, float]]:
    if dt <= 0:
        raise ValueError("dt must be positive")
    if steps < 0:
        raise ValueError("steps must be non-negative")
    theta = theta0
    omega = omega0
    integral = 0.0
    previous_error = -theta
    trajectory = []
    for _ in range(steps):
        error = -theta
        integral += error * dt
        derivative = (error - previous_error) / dt
        force = pid_control(error, integral, derivative, kp, ki, kd, force_limit)
        omega += (force - theta) * dt
        theta += omega * dt
        trajectory.append((theta, omega, force))
        previous_error = error
    return trajectory
