# Sprint 1: Fix greet() to return instead of print

## Sprint Goal

Fix the `greet()` function to return the greeting string instead of printing it so that all tests pass.

## Tasks

- [x] Fix greet() function and verify tests pass
  - [x] coder: Change `print(f"Hello, {name}!")` to `return f"Hello, {name}!"` in `greet.py` and confirm `pytest` passes
  - [x] _reviewer: Validate that `greet("World")` returns `"Hello, World!"` and no other behaviour changed

## Definition of Done

- [x] `greet.py` uses `return` instead of `print`
- [x] `pytest` exits with 0 failures
- [x] No other files modified
- [x] No deploykit changes required
