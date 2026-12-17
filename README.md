# AI Model Management System

A modular Python project for managing AI models through a centralized registry.

## Overview

This project demonstrates a simple and extensible architecture for managing different AI models using Object-Oriented Programming principles.

It includes:
- Abstract base class for AI models.
- Model registration and retrieval.
- Multiple model implementations.
- Dependency Injection for tokenizers.
- Custom exception handling.
- Logging system.
- Automated testing with Pytest.

**Note:** The included models are demonstration implementations, not trained machine learning models or actual LLMs.

## Project Structure

```text
ai_model_management_system/
├── ai_model_manager/
│   ├── __init__.py
│   ├── base.py
│   ├── registry.py
│   ├── models.py
│   ├── tokenizer.py
│   ├── exceptions.py
│   └── logger.py
├── tests/
│   ├── test_models.py
│   ├── test_registry.py
│   └── test_tokenizer.py
├── logs/
├── main.py
└── README.md
```

## Technologies

- Python
- Object-Oriented Programming
- Abstract Base Classes
- Dependency Injection
- Logging
- Pytest

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd ai_model_management_system
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install pytest
```

## Usage

Run the application:

```bash
python main.py
```

## Running Tests

```bash
pytest -v
```

## Future Improvements

- Integration with real LLM APIs.
- Support for additional model types.
- Improved model configuration.
- Production deployment.

## Learning Objectives

This project demonstrates practical Python software engineering concepts that are useful when building AI applications.