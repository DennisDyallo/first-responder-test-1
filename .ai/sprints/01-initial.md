# Sprint 01: Fix greet() to return instead of print

## Sprint Goal

Change `greet()` from printing to returning the greeting string, add edge-case handling for empty/None input, and verify all behavior with tests.

## Tasks

- [x] Fix greet function and add edge-case handling with tests
  - [x] python-coder: Change `print()` to `return` in `greet(name)`, add guard for `None`/empty `name` to return `"Hello!"`, update `if __name__ == "__main__"` block to `print(greet("World"))`, and add test cases for `greet(None)` and `greet("")` returning `"Hello!"`
  - [x] _reviewer: Run `test_greet.py`, confirm all tests pass, verify `greet("Alice")` returns `"Hello, Alice!"`, `greet(None)` returns `"Hello!"`, `greet("")` returns `"Hello!"`, and no output is printed by `greet()` itself

## Definition of Done

- [x] `greet(name)` returns `"Hello, {name}!"` as a string (not `None`)
- [x] `greet(None)` and `greet("")` both return `"Hello!"`
- [x] `greet()` produces no side effects (no `print` call)
- [x] `if __name__ == "__main__"` block prints via `print(greet("World"))`
- [x] All tests in `test_greet.py` pass
