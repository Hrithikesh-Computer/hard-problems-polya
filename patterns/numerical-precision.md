# Numerical Precision

- **Recognise it when:** geometry or simulation requires non-integer values, approximations, or iterative numerical methods.
- **Core idea:** distinguish modelling error, discretization error, and floating-point roundoff. Scale tolerances to the problem; prefer stable formulas and exact predicates where possible. Validate by invariants, limiting cases, and refinement.
- **Template code:** state tolerance, units, and expected error order beside the computation.
- **Problems that used it:**
- **Common pitfalls:** comparing floats with `==`; arbitrary global epsilon; subtracting nearly equal values; assuming smaller step always fixes an unstable scheme; ignoring accumulated error.
