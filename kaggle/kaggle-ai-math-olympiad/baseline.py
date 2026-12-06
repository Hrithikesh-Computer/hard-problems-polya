def majority_answer(candidates: list[str]) -> str:
    if not candidates:
        raise ValueError("candidates must not be empty")
    frequencies: dict[str, int] = {}
    for candidate in candidates:
        frequencies[candidate] = frequencies.get(candidate, 0) + 1
    return max(frequencies, key=lambda candidate: (frequencies[candidate], candidate))


def verified_answer(candidates: list[str], verifier) -> str | None:
    for candidate in candidates:
        if verifier(candidate):
            return candidate
    return None


def answer_confidence(candidates: list[str]) -> dict[str, float]:
    if not candidates:
        return {}
    frequencies: dict[str, int] = {}
    for candidate in candidates:
        frequencies[candidate] = frequencies.get(candidate, 0) + 1
    return {candidate: count / len(candidates) for candidate, count in frequencies.items()}
