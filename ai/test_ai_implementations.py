import importlib.util
import random

base = r"c:\Users\HP\Documents\GitHub\hard-problems-polya"

def load(name: str, path: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module

mlp = load('mlp_training', base+r'\ai\mlp-from-scratch-xor\solution.py')
trained = mlp.train_xor(hidden_size=8, epochs=3000, seed=3)
assert trained['predictions'] == [0, 1, 1, 0], trained['predictions']
assert trained['losses'][0] >= trained['losses'][-1]

gan = load('gan_toy', base+r'\ai\gan-tiny-synthetic-images\solution.py')
assert gan.distribution_divergence([0.0, 1.0], [0.0, 1.0]) == 0.0
assert gan.moment_distance([0.0, 1.0], [0.0, 1.0]) == 0.0

diffusion = load('diffusion_toy', base+r'\ai\diffusion-denoising-toy\solution.py')
mean, std = diffusion.gaussian_parameters([1.0, 1.0, 1.0])
assert mean == 1.0 and std == 0.0
schedule = diffusion.linear_noise_schedule(5)
assert len(schedule) == 5

fairness = load('fairness', base+r'\ai\model-calibration-fairness\solution.py')
assert abs(fairness.calibration_error([0, 1, 0, 1], [0.1, 0.9, 0.2, 0.8])-0.15) < 0.2
demo = fairness.demographic_parity([0, 1, 0, 1], [0, 1, 1, 1], [0, 0, 1, 1])
assert set(demo) == {0, 1}

nas = load('nas', base+r'\ai\neural-architecture-search\solution.py')
models = [{'accuracy': 0.9, 'cost': 10}, {'accuracy': 0.8, 'cost': 5}, {'accuracy': 0.7, 'cost': 8}]
assert len(nas.pareto_frontier(models)) == 2

randomizer = random.Random(1)
for n in range(1, 50):
    values = [randomizer.random()*10 for _ in range(n)]
    mean, std = diffusion.gaussian_parameters(values)
    assert mean >= 0.0

print('ai-implementations: passed')
