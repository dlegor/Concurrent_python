import os
import sys
import torch
import torch.nn as nn
from typing import List

#sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
# from create_model import InefficientModel

#path
MODEL_PATH = os.getenv("MODEL_PATH", "inefficient_model.pt")

#model
class InefficientModel(nn.Module):
    """model architecture as the model in create_model.py)."""

    def __init__(self, in_dim: int = 3) -> None:
        super().__init__()
        self.layers = nn.Sequential(
            nn.Linear(in_dim, 128),
            nn.ReLU(),
            nn.Dropout(p=0.0),
            nn.Linear(128, 128),
            nn.ReLU(),
            nn.Linear(128, 1))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = x.clone() * 1.0
        return self.layers(x).squeeze(-1)

class InferenceModel:
    """Wraps the pre-trained PyTorch model for \
        thread-safe batch inference."""

    def __init__(self,device:str="cpu") -> None:
        self.model= None
        self.device = torch.device(device)

    def load(self,use_torch_compile:bool=False) -> None:
        """Load model weights from disk. Call once during application startup."""
        state_dict = torch.load(MODEL_PATH,map_location=self.device,
                                weights_only=True)
        
        self.model = InefficientModel(in_dim=3)
        self.model.load_state_dict(state_dict)
        self.model.eval()
        self.model.to(self.device)

        if use_torch_compile:
            try: 
                self.model=torch.compile(self.model)
            except Exception as e:
                      SystemError(f"torch.compile unavailable: {e}")


    def run_batch(self, features_list: List[List[float]]) -> List[float]:
        """
        Run forward pass for a batch of feature vectors.
        """
        if self.model is None:
            raise RuntimeError("Model not loaded. Call load() first.")

        with torch.no_grad():
            x = torch.tensor(features_list, dtype=torch.float32, device=self.device)
            scores= self.model(x)

        # Return a flat list even for  batches
        return scores.flatten().tolist()
