import importlib.util

base=r"c:\Users\HP\Documents\GitHub\hard-problems-polya"
spec=importlib.util.spec_from_file_location('transformer',base+r'\ai\tiny-transformer-copy-task\solution.py')
module=importlib.util.module_from_spec(spec);assert spec.loader;spec.loader.exec_module(module)

batch=module.generate_copy_batch(20,2,8,16,seed=11)
assert all(len(sequence)==len(target) for sequence,target in batch)
assert all(sequence==target for sequence,target in batch)
mask=module.attention_mask(5)
assert mask[2][1]==0.0
assert mask[1][3]==float('-inf')
print('transformer-attention: passed')
