# Sprint 01: Fix greet() to return instead of print

## Sprint Goal

Fix the `greet()` function bug where it uses `print()` instead of `return`, add unit tests, and create a README.

## Context

- `greet.py` has a `greet(name)` function that prints instead of returning the greeting string
- `test_greet.py` already exists with two correct test cases that currently fail (function returns `None`)
- `deploykit.yaml` is pre-configured and needs no changes for this fix
- `.github/workflows/deploy.yaml` exists and must not be modified

## Tasks

- [x] Fix greet function and verify tests pass
  - [x] python-coder: Change `print(f"Hello, {name}!")` to `return f"Hello, {name}!"` in `greet.py`, verify existing tests in `test_greet.py` pass with pytest, and add any additional edge-case tests if warranted
  - [x] _reviewer: Run `pytest test_greet.py -v` and confirm all tests pass, verify `greet("World")` returns `"Hello, World!"` as a plain string (not `None`), and check that `__main__` block still works correctly

- [x] Create README and finalize
  - [x] python-coder: Create `README.md` documenting what the app does, how to run locally (prerequisites, install, run), and deployment info referencing deploykit.yaml. Keep it concise per task requirements
  - [x] _reviewer: Validate README.md exists with all required sections (description, local run instructions, deployment info), confirm no changes were made to `deploykit.yaml` or `.github/workflows/deploy.yaml`

## Definition of Done

- [x] `greet(name)` returns a plain string `"Hello, {name}!"` instead of printing it
- [x] All unit tests pass (`pytest test_greet.py`)
- [x] `python greet.py` prints `Hello, World!` (not `None`)
- [x] `README.md` exists with: app description, local run instructions, deployment info
- [x] `deploykit.yaml` is unchanged from its original state
- [x] `.github/workflows/deploy.yaml` is unchanged
