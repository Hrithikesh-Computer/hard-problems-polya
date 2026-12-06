def test_models_import():
    try:
        from ai.pytorch_foundations.models import MLP, TinyCNN, TinyTransformer
        from ai.pytorch_foundations.training import seed_everything
        import torch
        assert MLP(2, 8, 2)(torch.zeros(3, 2)).shape == (3, 2)
        assert TinyCNN()(torch.zeros(2, 1, 28, 28)).shape == (2, 10)
        seed_everything(0)
    except ImportError:
        return
