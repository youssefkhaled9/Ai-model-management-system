from abc import ABC, abstractmethod


class AIModel(ABC):

    def __init__(self, name: str, version: str):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Model name must be a non-empty string")
        if not isinstance(version, str) or not version.strip():
            raise ValueError("Model version must be a non-empty string")
        self.name = name.strip()
        self.version = version.strip()

    @abstractmethod
    def predict(self, input_data: str) -> str:
        pass