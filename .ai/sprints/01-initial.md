# Sprint 1: Fix greet() Bug

## Sprint Goal

Fix the `greet()` function to return the greeting string instead of printing it, making all tests pass.

## Tasks

- [x] Fix greet() return value and verify tests pass
  - [x] coder: Change `print(f"Hello, {name}!")` to `return f"Hello, {name}!")` in `greet.py` and confirm `pytest test_greet.py` passes
  - [x] _reviewer: Validate `greet("World")` returns `"Hello, World!"` and no stdout side effects remain

## Definition of Done

- [x] `greet.py` uses `return` instead of `print`
- [x] `pytest test_greet.py` exits with code 0 and all assertions pass
- [x] No new dependencies introduced
- [x] `deploykit.yaml` unchanged (no external calls, no infra additions required)
