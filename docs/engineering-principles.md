# Engineering Principles

## Decide

- Start with a precise problem contract: inputs, constraints, expected output,
  and edge cases.
- Follow Pólya's order: understand, plan a simpler case, implement, then look
  back. Do not select an algorithm before checking what the constraints permit.
- Keep core algorithm practice separate from auxiliary experiments so the
  progress dashboard remains meaningful.

## Review and test

- Prefer a simple reference implementation before an optimized one.
- Use deterministic edge cases and fixed-seed differential or stress tests
  where a reference is practical.
- State the invariant, correctness argument, and time/space costs. Passing
  tests is evidence, not a proof.
- Promote a problem to `Solved` only when it meets the evidence checklist in
  the README; keep unverified ratings and status claims explicit.

## Keep the work reproducible

- Use the repository checks and locked development dependencies.
- Avoid machine-specific paths and undocumented environment assumptions.
- Follow the documented tooling freeze: improve existing checks or measure
  independent solves instead of adding infrastructure during the freeze.

## Version and release

Use semantic versions (`MAJOR.MINOR.PATCH`) for releases and matching `vX.Y.Z`
Git tags. Update `CHANGELOG.md` from verified changes. Create a release only
from a reviewed, clean commit; package metadata alone is not evidence that a
version has been released.
