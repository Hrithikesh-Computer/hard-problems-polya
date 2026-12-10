from test_support import load_module

solution = load_module("lorenz_solution", r"physics\lorenz-system-chaos\solution.py")


def test_origin_is_an_equilibrium_and_rk4_preserves_it() -> None:
    origin = (0.0, 0.0, 0.0)

    assert solution.lorenz(origin, 10.0, 28.0, 8 / 3) == origin
    assert solution.rk4_step(origin, 0.01, 10.0, 28.0, 8 / 3) == origin


def test_lorenz_symmetry_is_preserved_by_vector_field() -> None:
    state = (1.2, -0.7, 3.4)
    mirrored = (-state[0], -state[1], state[2])
    derivative = solution.lorenz(state, 10.0, 28.0, 8 / 3)
    mirrored_derivative = solution.lorenz(mirrored, 10.0, 28.0, 8 / 3)

    assert mirrored_derivative == (-derivative[0], -derivative[1], derivative[2])
