# Design Overview

## 1. Overview

A minimal Python module providing a `greet()` function that returns a formatted greeting string. The current implementation has a bug: `greet()` uses `print()` (which outputs to stdout and returns `None`) instead of `return`, causing all tests to fail. The fix is to replace `print()` with `return` so the function returns the greeting string to the caller.

## 2. Architecture

The project is a single-module Python application with two files:

```
repo/
  greet.py          # Core module — greet() function
  test_greet.py     # Test suite — pytest tests for greet()
  deploykit.yaml    # Yubico deploykit deployment config
  .github/workflows/deploy.yaml  # CI/CD pipeline
  GOAL.md           # Task description
```

There are no external dependencies, no web framework, and no infrastructure requirements. The architecture is intentionally flat: one function, one test file.

## 3. Key Components

### `greet.py` — Core Module

- **`greet(name: str) -> str`**: Accepts a name parameter and should return the string `"Hello, {name}!"`.
- **`__main__` block**: Allows direct execution (`python greet.py`) for manual testing.
- **Bug**: Line 3 uses `print(f"Hello, {name}!")` which sends output to stdout and implicitly returns `None`. Must be changed to `return f"Hello, {name}!"`.

### `test_greet.py` — Test Suite

- **`test_greet_returns_string()`**: Asserts `greet("Alice")` returns `"Hello, Alice!"`.
- **`test_greet_world()`**: Asserts `greet("World")` returns `"Hello, World!"`.
- Both tests currently fail because `greet()` returns `None` instead of the expected string.

## 4. Data Flow

```
Caller (test or __main__)
  |
  v
greet(name)
  |
  v
Format string: f"Hello, {name}!"
  |
  v
return string to caller   <-- BUG: currently prints instead of returning
```

**Current (broken):** `greet("Alice")` -> prints `"Hello, Alice!"` to stdout -> returns `None` -> test asserts `None == "Hello, Alice!"` -> FAIL.

**Fixed:** `greet("Alice")` -> returns `"Hello, Alice!"` -> test asserts `"Hello, Alice!" == "Hello, Alice!"` -> PASS.

## 5. Technology Choices

| Choice | Rationale |
|--------|-----------|
| **Python** | Already in use; no language change needed |
| **pytest** | Test file uses pytest conventions (`test_` prefix, bare `assert`); standard Python testing |
| **No frameworks** | Pure function with no I/O, networking, or state — no framework needed |
| **No deployment changes** | Fix is a one-line code change with no new dependencies, egress, or infrastructure |

## 6. Implementation Plan

1. In `greet.py`, change `print(f"Hello, {name}!")` to `return f"Hello, {name}!"`.
2. Run `pytest test_greet.py` to verify both tests pass.
3. No changes to `deploykit.yaml` or `.github/workflows/deploy.yaml` required.
