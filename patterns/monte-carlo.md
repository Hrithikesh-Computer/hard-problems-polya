# Monte Carlo Methods

- **Recognise it when:** a quantity is an expectation/probability or high-dimensional integral, or exact enumeration is too expensive.
- **Core idea:** construct an unbiased estimator from random samples, then quantify uncertainty (standard error / confidence interval). Use reproducible seeds and compare convergence across sample counts.
- **Template code:** report estimate, sample count, seed, and uncertainty; use variance reduction only when its effect is measured.
- **Problems that used it:**
- **Common pitfalls:** correlated samples; hidden sampling bias; confusing standard deviation with standard error; stopping based on a lucky estimate; data leakage in evaluation.
