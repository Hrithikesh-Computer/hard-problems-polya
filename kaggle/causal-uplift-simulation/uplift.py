import numpy as np


def t_learners(features, treatment, outcome, learner_factory):
    features = np.asarray(features)
    treatment = np.asarray(treatment).reshape(-1)
    outcome = np.asarray(outcome).reshape(-1)

    treated = treatment == 1
    control = treatment == 0
    if not treated.any() or not control.any():
        raise ValueError("both treatment groups are required")

    treated_model = learner_factory().fit(features[treated], outcome[treated])
    control_model = learner_factory().fit(features[control], outcome[control])
    return treated_model.predict(features) - control_model.predict(features)


def uplift_curve(y_true, treatment, uplift, groups: int = 10):
    y_true = np.asarray(y_true).reshape(-1)
    treatment = np.asarray(treatment).reshape(-1)
    uplift = np.asarray(uplift).reshape(-1)

    order = np.argsort(uplift)[::-1]
    result = []
    boundaries = np.linspace(0, len(order), groups + 1, dtype=int)
    for end in boundaries[1:]:
        selected = order[:end]
        treated = treatment[selected] == 1
        control = treatment[selected] == 0
        treated_rate = float(y_true[selected][treated].mean()) if treated.any() else 0.0
        control_rate = float(y_true[selected][control].mean()) if control.any() else 0.0
        result.append((int(end), treated_rate - control_rate))
    return result
