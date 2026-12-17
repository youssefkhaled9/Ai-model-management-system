
from ai_model_manager.models import SentimentModel, DemoLLM
from ai_model_manager.registry import ModelRegistry
from ai_model_manager.tokenizer import SimpleTokenizer


registry = ModelRegistry()

tokenizer = SimpleTokenizer()

registry.register(SentimentModel())
registry.register(DemoLLM(tokenizer))

print("Available Models:")
print(registry.list_models())

model = registry.get("DemoLLM")

result = model.predict("Explain Artificial Intelligence")

print(result)
