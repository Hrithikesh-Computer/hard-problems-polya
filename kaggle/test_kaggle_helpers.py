import importlib.util

base = r"c:\Users\HP\Documents\GitHub\hard-problems-polya"

def load(name: str, path: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module

rolling = load('rolling', base+r'\kaggle\rolling-origin-validation.py')
splits = rolling.rolling_origin_splits(12, 6, 2)
assert len(splits) == 3
assert all(len(test) == 2 for _, test in splits[:-1])

toxic = load('toxic', base+r'\kaggle\toxic-comment-classification\baseline.py')
auc = toxic.average_column_auc([[0.9, 0.1], [0.8, 0.2], [0.2, 0.8], [0.1, 0.9]], [[1, 0], [1, 0], [0, 1], [0, 1]])
assert 0.0 <= auc <= 1.0

math_task = load('math_task', base+r'\kaggle\kaggle-ai-math-olympiad\baseline.py')
assert math_task.majority_answer(['A', 'B', 'A']) == 'A'
assert math_task.verified_answer(['bad', 'good'], lambda answer: answer == 'good') == 'good'

deepfake = load('deepfake', base+r'\kaggle\deepfake-detection-challenge\baseline.py')
assert deepfake.temporal_probability([0.1, 0.9]) == 0.5
assert deepfake.temporal_probability([0.1, 0.9], 'max') == 0.9

print('kaggle-helpers: passed')
