import torch
from torch.utils.data import Dataset, DataLoader


class XORDataset(Dataset):
    def __init__(self) -> None:
        self.inputs = torch.tensor([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]], dtype=torch.float32)
        self.targets = torch.tensor([0, 1, 1, 0], dtype=torch.long)

    def __len__(self) -> int:
        return len(self.inputs)

    def __getitem__(self, index: int) -> tuple[torch.Tensor, torch.Tensor]:
        return self.inputs[index], self.targets[index]


def xor_loader(batch_size: int = 4) -> DataLoader:
    return DataLoader(XORDataset(), batch_size=batch_size, shuffle=True)
