"""Provider selection stays explicit; no provider silently pretends to generate."""
import os
from .base import MockProvider
from .comfyui import ComfyUIProvider

def get_provider(kind="video", name=None):
    selected=(name or os.getenv("CINEMA_GENESIS_PROVIDER","mock")).lower()
    if selected == "mock":
        return MockProvider()
    if selected == "comfyui":
        return ComfyUIProvider()
    raise ValueError(f"Unknown {kind} provider: {selected}. Available: mock, comfyui")
