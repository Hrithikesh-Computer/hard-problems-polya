import importlib.util

base = r"c:\Users\HP\Documents\GitHub\hard-problems-polya\ai\reinforcement-learning-gridworld"
spec = importlib.util.spec_from_file_location("rl_gridworld", base + r"\solution.py")
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)

states = [(0, 0), (0, 1), (1, 1)]
actions = {state: [0] for state in states}
transition = lambda state, action: [((state[0]+1 if state[0] < 1 else state[0], state[1]), 1.0)]
rewards = lambda state, action, next_state: 1.0 if next_state == (1, 1) else 0.0
result = module.value_iteration(states, actions, transition, rewards, 0.9)
assert set(result["policy"]) == set(states)
assert all(result["values"][state] >= 0 for state in states)
print("gridworld-value-iteration: passed")
