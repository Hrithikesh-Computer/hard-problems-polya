import importlib.util
import random

base = r"c:\Users\HP\Documents\GitHub\hard-problems-polya\ai\tiny-transformer-copy-task"
spec = importlib.util.spec_from_file_location("transformer_copy", base + r"\solution.py")
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)

query = [1.0, 0.0, 0.0]
keys = [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [1.0, 0.0, 0.0]]
values = [[3.0], [7.0], [11.0]]
output = module.scaled_dot_product_attention(query, keys, values)
assert len(output) == 1 and abs(sum(output)-output[0]) < 1e-12
mask = module.attention_mask(4)
assert all(mask[i][j] == 0.0 for i in range(4) for j in range(i+1))
assert all(mask[i][j] == float('-inf') for i in range(4) for j in range(i+1, 4))
print("transformer-copy: passed")
