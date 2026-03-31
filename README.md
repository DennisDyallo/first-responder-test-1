# Greet

A simple Python utility that generates greeting strings. The `greet()` function takes a name and returns `"Hello, {name}!"`.

## Prerequisites

- Python 3.8+
- pytest (for running tests)

## Run locally

```bash
# Run directly
python greet.py

# Run tests
pytest test_greet.py
```

## Usage

```python
from greet import greet

message = greet("Alice")  # "Hello, Alice!"
```

## Deployment

This project is configured for Yubico infra-deploykit. See `deploykit.yaml` for the deployment configuration including app name, team, port, subdomain, and health check settings.
