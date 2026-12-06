import importlib.util

base = r"c:\Users\HP\Documents\GitHub\hard-problems-polya\ai\adversarial-neural-network"
spec = importlib.util.spec_from_file_location("adversarial_solution", base + r"\solution.py")
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)

image = [0.5, 0.5]
attacked = module.fgsm(image, [1.0, -1.0], 0.1)
assert all(0.0 <= pixel <= 1.0 for pixel in attacked)
assert attacked == [0.6, 0.4]
print("adversarial-fgsm: passed")
