import torch
from torch import nn


class MLP(nn.Module):
    def __init__(self, input_size: int, hidden_size: int, output_size: int) -> None:
        super().__init__()
        self.network = nn.Sequential(
            nn.Linear(input_size, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, output_size),
        )

    def forward(self, inputs: torch.Tensor) -> torch.Tensor:
        return self.network(inputs)


class TinyCNN(nn.Module):
    def __init__(self, channels: int = 1, classes: int = 10) -> None:
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(channels, 16, 3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(16, 32, 3, padding=1),
            nn.ReLU(),
            nn.AdaptiveAvgPool2d((1, 1)),
        )
        self.classifier = nn.Linear(32, classes)

    def forward(self, inputs: torch.Tensor) -> torch.Tensor:
        features = self.features(inputs).flatten(1)
        return self.classifier(features)


class TinyTransformer(nn.Module):
    def __init__(self, vocabulary_size: int, embedding_size: int = 32, heads: int = 4, layers: int = 2) -> None:
        super().__init__()
        self.embedding = nn.Embedding(vocabulary_size, embedding_size)
        encoder = nn.TransformerEncoderLayer(embedding_size, heads, batch_first=True)
        self.encoder = nn.TransformerEncoder(encoder, num_layers=layers)
        self.output = nn.Linear(embedding_size, vocabulary_size)

    def forward(self, tokens: torch.Tensor) -> torch.Tensor:
        embeddings = self.embedding(tokens)
        causal_mask = torch.triu(
            torch.ones(tokens.size(1), tokens.size(1), dtype=torch.bool, device=tokens.device), diagonal=1
        )
        return self.output(self.encoder(embeddings, mask=causal_mask))
