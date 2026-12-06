import itertools


def brute_policy(states: list[tuple[int, int]], actions: dict, evaluate) -> dict:
    """Enumerate policies for tiny grids; evaluate selects the best one."""
    action_lists = [actions[state] for state in states]
    best_policy = None
    best_score = float('-inf')
    for action_tuple in itertools.product(*action_lists):
        policy = dict(zip(states, action_tuple))
        score = evaluate(policy)
        if score > best_score:
            best_score = score
            best_policy = policy
    return best_policy
