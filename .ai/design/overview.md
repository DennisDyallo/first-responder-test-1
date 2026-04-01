# Design Overview: greet() Bug Fix

## 1. Overview

A minimal Python function `greet(name)` is broken: it calls `print(f"Hello, {name}!")` instead of returning the string. This causes `pytest` tests to fail because the function returns `None` rather than the expected string `"Hello, World!"`.

The fix is a single-line change. No architecture changes, no new dependencies.

## 2. Architecture

```
greet.py          ← Single Python module with one function
test_greet.py     ← pytest test suite asserting return value
```

No services, no network, no database. Flat file structure.

## 3. Key Components

| File | Responsibility |
|------|---------------|
| `greet.py` | Defines `greet(name: str) -> str`. Accepts a name, returns a formatted greeting string. |
| `test_greet.py` | Asserts `greet("World") == "Hello, World!"` using pytest. |

## 4. Data Flow

```
caller → greet(name) → returns f"Hello, {name}!" → caller receives string
```

Before fix: `greet()` prints to stdout and returns `None`. Test assertion fails.  
After fix: `greet()` returns the string. Test passes.

## 5. Technology Choices

| Choice | Rationale |
|--------|-----------|
| Python | Existing language of the codebase |
| pytest | Existing test framework |
| No new dependencies | Scope is a one-line bug fix |

## Fix

```python
# Before (broken)
def greet(name):
    print(f"Hello, {name}!")

# After (correct)
def greet(name):
    return f"Hello, {name}!"
```
