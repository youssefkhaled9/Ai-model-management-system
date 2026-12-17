
class AIModelError(Exception):
    """Base exception for the AI Model Management System."""


class DuplicateModelError(AIModelError):
    """Raised when trying to register a model with an existing name."""


class ModelNotFoundError(AIModelError):
    """Raised when a requested model does not exist."""


class InvalidModelInputError(AIModelError, ValueError):
    """Raised when model input is invalid."""
