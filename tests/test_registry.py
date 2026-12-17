
import pytest
from ai_model_manager.tokenizer import SimpleTokenizer
from ai_model_manager.models import SentimentModel, DemoLLM
from ai_model_manager.registry import ModelRegistry
from ai_model_manager.exceptions import (
    DuplicateModelError,
    ModelNotFoundError
)


def test_register_model():
    registry = ModelRegistry()
    model = SentimentModel()

    registry.register(model)

    assert registry.get("SentimentModel") is model


def test_register_duplicate_model():
    registry = ModelRegistry()

    registry.register(SentimentModel())

    with pytest.raises(DuplicateModelError):
        registry.register(SentimentModel())


def test_get_unknown_model():
    registry = ModelRegistry()

    with pytest.raises(ModelNotFoundError):
        registry.get("UnknownModel")


def test_list_models():
    registry = ModelRegistry()

    registry.register(SentimentModel())
    registry.register(DemoLLM(SimpleTokenizer()))

    assert registry.list_models() == [
        "SentimentModel",
        "DemoLLM"
    ]


def test_remove_model():
    registry = ModelRegistry()

    registry.register(SentimentModel())
    registry.remove("SentimentModel")

    assert registry.list_models() == []


def test_remove_unknown_model():
    registry = ModelRegistry()

    with pytest.raises(ModelNotFoundError):
        registry.remove("UnknownModel")


def test_reject_invalid_object():
    registry = ModelRegistry()

    with pytest.raises(TypeError):
        registry.register("not a model")
