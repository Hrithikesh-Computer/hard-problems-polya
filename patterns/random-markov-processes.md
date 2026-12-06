# Random Markov Processes

- **Recognise it when:** state changes probabilistically, stationary distributions, recurrence, hitting times, or Monte Carlo convergence appear.
- **Core idea:** model transitions with a matrix or sparse adjacency structure; distinguish finite-horizon probabilities from stationary behavior.
- **Template code:** construct the transition matrix, update state probabilities, and compare with repeated direct simulation.
- **Problems that used it:** random-walk Markov-chain challenge.
- **Common pitfalls:** missing self-loops, confusion about row/column orientation, conflating mean and mode, not checking irreducibility/aperiodicity.
