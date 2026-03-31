# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Caller behavior after fix

The `__main__` block currently does `print(greet("World"))` — since `greet` currently prints internally and returns `None`, this would print `None`. After the fix, `greet` returns a string, so `print(greet("World"))` would print the greeting correctly. Should the `__main__` block be left as-is (it will work correctly post-fix), or should it be changed to call `greet("World")` without the outer `print`? ---

- [x] Leave __main__ as-is (print(greet("World")))
- [ ] Remove outer print (just greet("World"))
- [ ] Remove __main__ block entirely
- [ ] No preference

> Notes: Leave as-is, it will work correctly after the fix.

---

### Q2: Docstring accuracy

The docstring already says `"""Return a greeting string for the given name."""` — which matches the intended behavior, not the current buggy implementation. Should the docstring be left as-is (it's already correct), updated to better reflect the fix, or left out of scope? ---

- [x] Leave as-is (already correct)
- [ ] Update to clarify the change was a bug fix
- [ ] Out of scope
- [ ] No preference

> Notes: Docstring is correct, no changes needed.

---

### Q3: Test runner

The tests in `test_greet.py` use pytest-style assertions. Is `pytest` the intended test runner, or should the fix include ensuring a specific test command works (e.g. `python -m pytest`, `pytest`, `python -m unittest`)? ---

- [x] pytest (default)
- [ ] python -m pytest
- [ ] unittest
- [ ] No preference
- [ ] No preference

> Notes: Use pytest.

---

### Q4: Greeting format ownership

The greeting format is currently `"Hello, {name}!"`. Is this format fixed, or is there any chance the task requires making it configurable (e.g. different greeting words, punctuation)?

- [x] Fixed format (Hello
- [ ] {name}!)
- [ ] Make configurable
- [ ] No preference
- [ ] No preference

> Notes: Fixed format, no configurability needed.

---

- [x] All questions answered (check when complete)
