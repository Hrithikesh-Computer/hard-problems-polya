# Geometry Primitives

- **Recognise it when:** integer-coordinate points, orientation, segment relations, polygon area, or distances are involved.
- **Core idea:** use dot and cross products. `cross(b-a, c-a)` gives orientation; its sign is exact for integer inputs if arithmetic does not overflow. Use squared distances when square roots are unnecessary.
- **Template code:**
  ```python
  def cross(a, b, c):
      return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
  ```
- **Problems that used it:**
- **Common pitfalls:** overflow in fixed-width types; collinear and duplicate points; endpoint-touching cases; inconsistent orientation convention; floating-point equality.
