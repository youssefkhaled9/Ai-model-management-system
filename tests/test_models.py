
import pytest
from ai_model_manager.base import AIModel
from ai_model_manager.tokenizer import SimpleTokenizer
from ai_model_manager.models import SentimentModel, DemoLLM
from ai_model_manager.exceptions import InvalidModelInputError


def test_sentiment_positive():
    model = SentimentModel()

    result = model.predict("I love this product")

    assert result == "Positive"


def test_sentiment_negative():
    model = SentimentModel()

    result = model.predict("This product is terrible")

    assert result == "Negative"


def test_sentiment_neutral():
    model = SentimentModel()

    result = model.predict("The product arrived today")

    assert result == "Neutral"


def test_sentiment_rejects_non_string():
    model = SentimentModel()

    with pytest.raises(TypeError):
        model.predict(123)


def test_demo_llm_response():
    model = DemoLLM(SimpleTokenizer())

    result = model.predict("Explain AI")

    assert "Explain AI" in result


def test_demo_llm_rejects_empty_input():
    model = DemoLLM(SimpleTokenizer())

    with pytest.raises(InvalidModelInputError):
        model.predict("")

class ConcreteModel(AIModel):

    def predict(self, input_data: str) -> str:
        return input_data


def test_model_rejects_empty_name():
    with pytest.raises(ValueError):
        ConcreteModel("", "1.0")


def test_model_rejects_empty_version():
    with pytest.raises(ValueError):
        ConcreteModel("TestModel", "")
