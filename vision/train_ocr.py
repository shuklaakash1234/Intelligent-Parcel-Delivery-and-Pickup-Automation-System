"""
Train OCR model (stub).
In production you would train a CNN/RNN/Transformer model here.
"""

import torch
import torch.nn as nn
import torch.optim as optim

class SimpleOCR(nn.Module):
    def __init__(self, num_classes=128):
        super().__init__()
        self.conv = nn.Sequential(
            nn.Conv2d(1, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2)
        )
        self.fc = nn.Linear(64 * 7 * 7, num_classes)

    def forward(self, x):
        x = self.conv(x)
        x = x.view(x.size(0), -1)
        return self.fc(x)

def train():
    print("Training OCR model… (stub)")
    # TODO: load dataset, train, and save
    model = SimpleOCR()
    torch.save(model.state_dict(), "ml/vision/models/cnn_ocr.pth")
    print("Model saved at ml/vision/models/cnn_ocr.pth")

if __name__ == "__main__":
    train()
