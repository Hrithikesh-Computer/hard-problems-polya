# Binary Search on the Answer

- **Recognise it when:** a numeric answer is minimized/maximized and feasibility is monotone as the candidate bound changes.
- **Core idea:** define `feasible(x)` and binary-search the first true or last true value. Prove monotonicity and bound the search domain.
- **Template code:**
  ```python
  lo, hi = lower_bound, upper_bound
  while lo < hi:
      mid = (lo + hi) // 2
      if feasible(mid):
          hi = mid
      else:
          lo = mid + 1
  answer = lo
  ```
- **Problems that used it:**
- **Common pitfalls:** wrong midpoint for last-true searches; infeasible sentinels; overflow in fixed-width languages; `feasible` accidentally not monotone.
