import json
from dataclasses import asdict
from pathlib import Path

import torch
from training import ExperimentConfig, seed_everything, train_model


def save_checkpoint(model: torch.nn.Module, path: str, extra: dict | None = None) -> None:
    state = {"model": model.state_dict()}
    if extra:
        state.update(extra)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    torch.save(state, path)


def run_experiment(
    model: torch.nn.Module, train_loader, config: ExperimentConfig, loss_function, output_directory: str
) -> dict:
    seed_everything(config.seed)
    losses = train_model(model, train_loader, config.epochs, config.learning_rate, loss_function)
    directory = Path(output_directory)
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "config.json").write_text(json.dumps(asdict(config), indent=2), encoding="utf-8")
    (directory / "losses.json").write_text(json.dumps(losses, indent=2), encoding="utf-8")
    save_checkpoint(model, str(directory / "checkpoint.pt"))
    return {"config": asdict(config), "losses": losses}
