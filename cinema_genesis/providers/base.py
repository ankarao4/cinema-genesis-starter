from abc import ABC, abstractmethod

class Provider(ABC):
    """Implement this interface for a real image/video/voice/music service."""
    @abstractmethod
    def generate(self, task: dict) -> dict:
        raise NotImplementedError

class MockProvider(Provider):
    def generate(self, task: dict) -> dict:
        return {"status": "planned", "provider": "mock",
                "message": "No external generation performed. Configure a provider adapter.",
                "task": task}
