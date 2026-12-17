
from ai_model_manager.base import AIModel
from ai_model_manager.exceptions import InvalidModelInputError
from ai_model_manager.tokenizer import Tokenizer

class SentimentModel(AIModel):

    def __init__(self):
        super().__init__(
            name="SentimentModel",
            version="1.0"
        )

        self.positive_words = [
            "good", "great", "excellent", "happy", "love"
        ]

        self.negative_words = [
            "bad", "terrible", "awful", "sad", "hate"
        ]

    def predict(self, input_data: str) -> str:
        if not isinstance(input_data, str):
            raise TypeError("Input must be a string")

        text = input_data.lower()

        positive_count = sum(
            word in text for word in self.positive_words
        )

        negative_count = sum(
            word in text for word in self.negative_words
        )

        if positive_count > negative_count:
            return "Positive"
        elif negative_count > positive_count:
            return "Negative"

        return "Neutral"




class DemoLLM(AIModel):

    def __init__(self, tokenizer: Tokenizer):
        super().__init__(
            name="DemoLLM",
            version="1.0"
        )

        self.tokenizer = tokenizer

    def predict(self, input_data: str) -> str:

        if not isinstance(input_data, str):
            raise TypeError("Input must be a string")

        if not input_data.strip():
            raise InvalidModelInputError("Input cannot be empty")

        tokens = self.tokenizer.encode(input_data)

        return (
            f"DemoLLM received {len(tokens)} tokens: "
            f"{input_data}"
        )
