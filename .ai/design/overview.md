# Design Overview

## 1. Overview

This project is a minimal Python greeting library. Its sole purpose is to expose a `greet(name)` function that returns a formatted greeting string. The current bug is that `greet()` calls `print()` instead of returning the string, causing all callers and tests that expect a return value to receive `None`.

The fix is a pure logic change: replace `print(f"Hello, {name}!")` with `return f"Hello, {name}!"`. No infrastructure, no dependencies, no deployment changes required.

---

## 2. Architecture

```
┌─────────────────────┐
│      greet.py       │
│  greet(name) → str  │
└────────┬────────────┘
         │ imported by
┌────────▼────────────┐
│   test_greet.py     │
│  pytest test suite  │
└─────────────────────┘
         │ optional CLI entry
┌────────▼────────────┐
│  __main__ block     │
│  print(greet(...))  │
└─────────────────────┘
```

Single-file library. No external services. No network calls. No storage.

---

## 3. Key Components

| Component | File | Responsibility |
|-----------|------|----------------|
| `greet()` | `greet.py` | Accepts a `name` string, returns `f"Hello, {name}!"` |
| `__main__` block | `greet.py` | CLI entry point — prints the result of `greet()` |
| Test suite | `test_greet.py` | Asserts `greet()` returns the correct string for given inputs |

---

## 4. Data Flow

```
Input: name (str)
  └─► greet(name)
        └─► returns f"Hello, {name}!"  ← fix: was print(), not return
              └─► caller uses return value (test assertion or print in __main__)
```

- Tests import `greet` directly and assert on the return value.
- The `__main__` block wraps the return value in `print()` for CLI output.
- No side effects inside `greet()` after the fix.

---

## 5. Technology Choices

| Choice | Rationale |
|--------|-----------|
| Python | Language the module is written in |
| pytest | Test runner; `test_greet.py` uses pytest-style functions |
| No dependencies | Pure stdlib — no `requirements.txt` needed |
| No infrastructure changes | Pure logic fix; `deploykit.yaml` unchanged |
