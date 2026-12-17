
from abc import ABC, abstractmethod


class Tokenizer(ABC):

    @abstractmethod
    def encode(self, text: str) -> list[str]:
        pass

    @abstractmethod
    def decode(self, tokens: list[str]) -> str:
        pass

class SimpleTokenizer(Tokenizer):

    def encode(self, text: str) -> list[str]:
        if not isinstance(text, str):
            raise TypeError("Text must be a string")

        return text.split()

    def decode(self, tokens: list[str]) -> str:
        if not isinstance(tokens, list):
            raise TypeError("Tokens must be a list")

        if not all(isinstance(token, str) for token in tokens):
            raise TypeError("Every token must be a string")

        return " ".join(tokens)