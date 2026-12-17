from ai_model_manager.logger import setup_logger, get_logger
from ai_model_manager.base import AIModel
from ai_model_manager.exceptions import (
    DuplicateModelError,
    ModelNotFoundError
)
from ai_model_manager.logger import setup_logger

logger = setup_logger()
logger = get_logger("registry")

class ModelRegistry:

    def __init__(self):
        self._models: dict[str, AIModel] = {}

    def register(self, model: AIModel) -> None:

        if not isinstance(model, AIModel):
            raise TypeError("Only AIModel instances can be registered")

        if model.name in self._models:
            raise DuplicateModelError(
                f"Model '{model.name}' is already registered"
            )

        self._models[model.name] = model
        logger.info("Model '%s' registered successfully", model.name)

    def get(self, name: str) -> AIModel:

        if name not in self._models:
            raise ModelNotFoundError(
                f"Model '{name}' was not found"
            )
        logger.info("Model '%s' retrieved successfully", name)
        return self._models[name]

    def list_models(self) -> list[str]:
        return list(self._models.keys())

    def remove(self, name: str) -> None:

        if name not in self._models:
            logger.warning("Model '%s' was not found", name)
            raise ModelNotFoundError(
                f"Model '{name}' was not found"
            )

        del self._models[name]
        logger.info("Model '%s' removed successfully", name)
