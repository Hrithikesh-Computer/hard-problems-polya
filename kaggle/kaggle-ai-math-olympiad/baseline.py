def majority_answer(candidates: list[str]) -> str:
    frequencies: dict[str, int] = {}
    for candidate in candidates:
        frequencies[candidate] = frequencies.get(candidate, 0)+1
    return max(frequencies, key=frequencies.get)


def verified_answer(candidates: list[str], verifier) -> str | None:
    for candidate in candidates:
        if verifier(candidate):
            return candidate
    return None
