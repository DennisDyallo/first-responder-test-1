# Design Overview

## 1. Overview

A minimal Python utility that provides a `greet()` function returning a formatted greeting string. The current bug causes tests to fail because `greet()` uses `print()` instead of `return`, producing `None` instead of the expected string value.

## 2. Architecture

Single-file Python module with no external dependencies.

```
greet.py
└── greet(name) → str
```

## 3. Key Components

| Component | File | Responsibility |
|-----------|------|----------------|
| Greet function | `greet.py` | Accepts a name, returns `"Hello, {name}!"` |
| Test suite | `test_greet.py` | Validates return value via pytest assertions |

## 4. Data Flow

```
caller → greet(name: str) → "Hello, {name}!" → caller
```

Input: a name string. Output: a formatted greeting string. No I/O, no side effects.

## 5. Technology Choices

| Choice | Rationale |
|--------|-----------|
| Python | Existing language for this module |
| pytest | Existing test framework (`test_greet.py`) |
| f-string | Idiomatic Python string interpolation |

## Fix Summary

Change `greet()` from `print(f"Hello, {name}!")` to `return f"Hello, {name}!"`. No other changes required. No deploykit impact.
