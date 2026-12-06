# Interval Dynamic Programming

- **Recognise it when:** a solution combines contiguous subranges, or a choice splits an interval into smaller intervals.
- **Core idea:** define `dp[l][r]` for an interval, then enumerate its final split/choice in increasing interval length. State boundary and empty-interval conventions first.
- **Template code:**
  ```python
  for length in range(1, n + 1):
      for left in range(n - length + 1):
          right = left + length - 1
          # combine valid smaller intervals
  ```
- **Problems that used it:**
- **Common pitfalls:** missing empty ranges; incorrect split bounds; transition depends on a state not yet computed; cubic complexity overlooked.
