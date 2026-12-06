import importlib.util
base=r"c:\Users\HP\Documents\GitHub\hard-problems-polya\ai\cnn-from-scratch-filters"
spec=importlib.util.spec_from_file_location('cnn',base+r'\solution.py');m=importlib.util.module_from_spec(spec);assert spec.loader;spec.loader.exec_module(m)
image=[[1.0]*5 for _ in range(5)]
kernel=[[1.0,0.0,-1.0],[1.0,0.0,-1.0],[1.0,0.0,-1.0]]
output=m.convolve2d(image,kernel,padding=1)
assert len(output)==5 and len(output[0])==5
pooled=m.max_pool([[1.0,3.0],[2.0,4.0]])
assert pooled==[[4.0]]
print('cnn-filters: passed')
