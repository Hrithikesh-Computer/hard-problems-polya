def box_brute_force(image: list[float], epsilon: float, predict, candidate_values: tuple[float, ...] = (0.0, 0.5, 1.0)):
    """Dense candidate search for very small binary inputs."""
    from itertools import product

    best = image[:]
    best_correct = True
    for perturbation in product(candidate_values, repeat=len(image)):
        candidate = tuple(max(0.0, min(1.0, image[i] + epsilon * perturbation[i])) for i in range(len(image)))
        if not predict(candidate):
            best = list(candidate)
            best_correct = False
            break
    return best, best_correct
