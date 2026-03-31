# Design Overview

## 1. Overview

A simple Python utility module providing a `greet()` function that generates greeting strings. The current implementation has a bug: it uses `print()` instead of `return`, causing the function to output to stdout and return `None`. The fix changes `print` to `return` so callers receive the greeting as a plain string.

## 2. Architecture

This is a single-module utility with no external dependencies or services. The architecture is minimal by design:

```
greet.py          — Core module: greet(name) → str
test_greet.py     — Unit tests (pytest)
deploykit.yaml    — Yubico infra-deploykit deployment config
```

There is no HTTP server, database, or external integration. The `deploykit.yaml` exists for CI/CD pipeline integration but requires no changes for this fix since the code has no infrastructure dependencies.

## 3. Key Components

### `greet.py`
- **`greet(name: str) -> str`** — Takes a name parameter, returns `"Hello, {name}!"`.
- **`__main__` block** — CLI entry point that prints the result of `greet("World")`.

### `test_greet.py`
- **`test_greet_returns_string`** — Verifies `greet("Alice")` returns `"Hello, Alice!"`.
- **`test_greet_world`** — Verifies `greet("World")` returns `"Hello, World!"`.

### `deploykit.yaml`
- Pre-configured for Yubico infra-deploykit. No modifications needed — the fix introduces no new egress, secrets, infrastructure, or environment variables.

## 4. Data Flow

```
Caller
  │
  ▼
greet(name)
  │
  ├─ CURRENT (bug): print(f"Hello, {name}!") → stdout, returns None
  │
  └─ FIXED:         return f"Hello, {name}!") → returns "Hello, {name}!" as str
```

The `__main__` block wraps the call in `print()`, so after the fix it will correctly print the returned string instead of printing inside `greet()` and then printing `None`.

## 5. Technology Choices

| Choice | Rationale |
|--------|-----------|
| **Python** | Existing codebase language; no reason to change for a bug fix |
| **pytest** | Tests already use pytest conventions (`test_` prefix, `assert`); no framework import needed |
| **No dependencies** | Pure standard library — f-string formatting only |
| **No deploykit changes** | Fix is purely in-memory string manipulation with no I/O, networking, or storage |

## 6. Changes Required

1. **`greet.py` line 3**: Change `print(f"Hello, {name}!")` to `return f"Hello, {name}!"`
2. **`test_greet.py`**: Already exists with correct assertions — tests will pass after the fix (currently they fail because `greet()` returns `None`)
3. **`deploykit.yaml`**: No changes needed
4. **`README.md`**: Create as final step per task requirements
