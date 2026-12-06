# PDE Finite Differences

- **Recognise it when:** a quantity varies over space and time, and the continuous field equation is to be approximated on a grid.
- **Core idea:** discretize derivatives, apply boundary/initial conditions, and analyze stability and convergence. Compare explicit and implicit schemes; refine spatial and temporal grids separately.
- **Template code:** write the stencil and stability condition before implementing; test on a case with a known solution.
- **Problems that used it:**
- **Common pitfalls:** violating CFL/stability limits; incorrect boundary indexing; mixing grid spacing and time step; assuming a visually smooth result is accurate.
