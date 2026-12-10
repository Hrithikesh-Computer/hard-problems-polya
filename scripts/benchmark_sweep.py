import random


def benchmark_seeds(objective, seeds: list[int]) -> dict:
    """Run an objective under fixed seeds and summarize aggregate statistics."""
    results = []
    for seed in seeds:
        random.seed(seed)
        results.append({"seed": seed, "score": objective(seed)})
    scores = [result["score"] for result in results]
    mean = sum(scores) / len(scores)
    variance = sum((score - mean) ** 2 for score in scores) / len(scores)
    return {"results": results, "mean": mean, "variance": variance, "standard_deviation": variance**0.5}
