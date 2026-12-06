# Bellman Dynamic Programming

- **Recognise it when:** an agent chooses actions over states with rewards, terminal states, or stochastic transitions.
- **Core idea:** the optimal value from a state equals the maximum expected immediate reward plus discounted future value.
- **Template code:** initialize values, repeatedly evaluate all states/actions using the one-step transition model, extract a greedy policy, and measure Bellman residual.
- **Problems that used it:**
  - Reinforcement-learning gridworld.
- **Common pitfalls:** continuous-state discretization, incorrect discounting, terminal-state self-loops, ties, and noisy online updates without enough exploration.
