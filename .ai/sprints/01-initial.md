# Sprint 01 — Fix greet() return bug

## Sprint Goal

Fix the `greet()` function to return the greeting string instead of printing it, so that all existing tests pass.

## Tasks

- [x] Fix greet() to return instead of print and verify tests pass
  - [x] coder: In `greet.py` line 3, change `print(f"Hello, {name}!")` to `return f"Hello, {name}!"`. Run `pytest test_greet.py` and confirm both `test_greet_returns_string` and `test_greet_world` pass.
  - [x] _reviewer: Run `pytest test_greet.py` independently and verify 2 tests pass with exit code 0. Confirm `greet("Alice")` returns `"Hello, Alice!"` (not `None`). Check that no other files were modified unnecessarily.

## Definition of Done

- [x] `greet.py` uses `return` instead of `print` on line 3
- [x] `pytest test_greet.py` passes with 2/2 tests green
- [x] No changes to `deploykit.yaml` or `.github/workflows/deploy.yaml`
- [x] No new dependencies or files introduced
