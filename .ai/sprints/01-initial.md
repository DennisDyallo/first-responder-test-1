# Sprint 1: Fix greet() Return Value

## Sprint Goal
Fix `greet()` to return its greeting string instead of printing it so all tests pass.

## Tasks

- [x] Fix the greet function and verify tests pass
  - [x] coder: In `greet.py`, replace `print(f"Hello, {name}!")` with `return f"Hello, {name}!"`, then run `pytest` to confirm all tests pass
  - [x] _reviewer: Confirm `greet()` returns the correct string and no tests are failing

## Definition of Done

- `greet(name)` returns `"Hello, {name}!"` as a string
- `print` is no longer called inside `greet()`
- All existing pytest tests pass with zero failures
- No new tests added or removed
