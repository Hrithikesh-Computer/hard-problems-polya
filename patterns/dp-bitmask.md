# Bitmask Dynamic Programming

- **Recognise it when:** the state is a subset of a small universe, often with order or endpoint information.
- **Core idea:** encode selected elements as bits. A typical state is `dp[mask][last]`; add an unselected element and update. Complexity is often `O(2^n n)` or `O(2^n n^2)`.
- **Template code:**
  ```python
  for mask in range(1 << n):
      for last in range(n):
          if mask & (1 << last):
              # extend to an unset bit
              pass
  ```
- **Problems that used it:**
- **Common pitfalls:** `n` too large for memory/time; confusing bit index and element; initializing unreachable states; forgetting subset-order requirements.
