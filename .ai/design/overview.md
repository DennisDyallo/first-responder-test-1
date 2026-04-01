# Design Overview

## 1. Overview

This project provides a `greet()` utility function in Python that returns a formatted greeting string. The current implementation incorrectly uses `print()` instead of `return`, causing all tests to fail. The fix is a one-line change to make the function return its output rather than printing it.

## 2. Architecture

```
greet.py          — Pure function library (no I/O side effects)
test_greet.py     — pytest test suite validating return values
```

No web service, database, or deployment changes are required. This is a standalone Python library function.

## 3. Key Components

| Component | Responsibility |
|-----------|---------------|
| `greet.py` | Defines `greet(name: str) -> str`, returns `"Hello, {name}!"` |
| `test_greet.py` | pytest tests asserting the return value of `greet()` |

## 4. Data Flow

```
caller → greet(name) → returns "Hello, {name}!"
```

Input: a name string argument  
Output: a formatted greeting string  
Side effects: none (after fix)

## 5. Technology Choices

| Choice | Rationale |
|--------|-----------|
| Python | Language the function is written in |
| pytest | Existing test framework; no new tests needed |

## Fix Summary

**Root cause:** `greet()` calls `print(f"Hello, {name}!")` instead of `return f"Hello, {name}!"`. `print()` returns `None`, so all test assertions on the return value fail.

**Fix:** Replace `print(...)` with `return ...` in `greet.py`.

**Scope:** Single-line change, no deployment impact, no infrastructure changes needed.
