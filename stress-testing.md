# Stress Testing

## Required tests

1. Construct every degenerate case listed in the notes.
2. Generate 100–10,000 random small instances.
3. Compare the fast implementation with an independent brute force.
4. Record at least one failing random case, if found.
5. Repeat after implementation is complete without re-reading solution code.

## Python convention

- Put each brute force in `brute.py`.
- Put the target implementation in `solution.py`.
- Keep public function signatures stable.
- Generate tests without third-party packages.
- Use `assert` or `unittest` for validation.

Example loop:

```python
for _ in range(1000):
    case = generate_small_case()
    assert solution(case) == brute(case)
```
