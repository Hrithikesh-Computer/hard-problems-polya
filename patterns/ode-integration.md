# ODE Integration

- **Recognise it when:** a system evolves continuously by a differential equation and a closed-form solution is unavailable or inconvenient.
- **Core idea:** specify state, derivative, units, and initial conditions. Compare methods (Euler, RK4, symplectic Verlet) by accuracy, stability, and conservation needs; verify by reducing the step size.
- **Template code:** record the update equations and run at `h`, `h/2`, and `h/4` to inspect convergence.
- **Problems that used it:**
- **Common pitfalls:** wrong units; unstable step size; evaluating derivatives at the wrong intermediate state; using a non-symplectic method for long-term Hamiltonian dynamics without checking energy drift.
