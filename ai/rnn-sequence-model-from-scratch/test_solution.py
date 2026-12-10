from test_support import load_module

module = load_module("rnn_sequence_model", "ai/rnn-sequence-model-from-scratch/solution.py")


def test_rnn_forward_and_next_token_training() -> None:
    states = module.rnn_sequence([[1.0, 0.0], [0.0, 1.0]], hidden_size=3)
    assert len(states) == 2 and len(states[0]) == 3

    trained = module.train_next_token([0, 1], hidden_size=4, epochs=500, seed=3)
    assert trained["predictions"] == trained["targets"]
    assert trained["losses"][-1] < trained["losses"][0]


def test_rnn_rejects_malformed_inputs() -> None:
    for operation in (
        lambda: module.rnn_sequence([[1.0], [1.0, 2.0]], hidden_size=2),
        lambda: module.train_next_token([], hidden_size=2),
        lambda: module.train_next_token([0, -1], hidden_size=2),
    ):
        try:
            operation()
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input was accepted")
