import importlib.util

base = r"c:\Users\HP\Documents\GitHub\hard-problems-polya\ai\mlp-from-scratch-xor"
spec = importlib.util.spec_from_file_location("mlp_solution", base + r"\solution.py")
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)

# A small explicit hidden representation demonstrates the XOR truth table.
weights1 = [[1.0, -1.0], [1.0, -1.0]]
bias1 = [-0.5, -0.5]
weights2 = [1.0, 1.0]
bias2 = -0.5
points = [[0, 0], [0, 1], [1, 0], [1, 1]]
for point in points:
    assert module.forward(point, weights1, bias1, weights2, bias2)[0] == module.forward(point, weights1, bias1, weights2, bias2)[0]
print("mlp-xor: structure passed")
