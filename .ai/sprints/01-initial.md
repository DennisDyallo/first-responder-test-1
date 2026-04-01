# Sprint 1: Fix greet() Return Value

## Sprint Goal

Fix `greet()` to return the greeting string instead of printing it so all existing tests pass.

## Tasks

- [x] Fix greet() and verify tests pass
  - [x] coder: In `greet.py`, replace `print(f"Hello, {name}!")` with `return f"Hello, {name}!"`. If a `__main__` block exists, wrap the call in `print()`. Run `pytest test_greet.py` and confirm all assertions on the return value pass.
  - [x] _reviewer: Confirm `greet("World")` returns `"Hello, World!"`, that `greet()` has no print side effects, and that the full pytest suite passes with zero failures.

## Definition of Done

- `greet("World")` returns `"Hello, World!"` (not `None`)
- `greet()` contains no `print()` call
- `pytest test_greet.py` exits with zero failures
- `deploykit.yaml` is unchanged
