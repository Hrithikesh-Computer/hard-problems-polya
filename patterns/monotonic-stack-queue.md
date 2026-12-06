# Monotonic Stack and Queue

- **Recognise it when:** nearest greater/smaller elements, next event, or sliding-window extrema are needed.
- **Core idea:** maintain candidates in monotone order and discard any candidate dominated by a newer one. Each item enters and leaves at most once.
- **Template code:**
  ```python
  stack = []
  for i, value in enumerate(values):
      while stack and should_pop(values[stack[-1]], value):
          j = stack.pop()
          # resolve j using i
      stack.append(i)
  ```
- **Problems that used it:**
- **Common pitfalls:** strict vs non-strict comparison with duplicates; resolving remaining items; storing indices for widths; deque expiration at the window boundary.
