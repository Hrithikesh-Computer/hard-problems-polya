from test_support import load_module

module = load_module("adversarial_solution", "ai/adversarial-neural-network/solution.py")


def test_fgsm_bounds_and_direction() -> None:
    image = [0.5, 0.5]
    attacked = module.fgsm(image, [1.0, -1.0], 0.1)

    assert all(0.0 <= pixel <= 1.0 for pixel in attacked)
    assert attacked == [0.6, 0.4]
