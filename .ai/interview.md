# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Language and file location

Which file contains the `greet()` function, and what language is it written in? The repo appears to be a .NET/C# project but the bug description sounds like Python.

- [x] Python
- [ ] C#
- [ ] JavaScript
- [ ] Other
- [ ] No preference

> Notes: It's in `greet.py`, Python.

---

### Q2: Expected return value

What should `greet()` return — a plain string like `"Hello, World!"`, or does it accept a name parameter (e.g., `greet("Alice")` → `"Hello, Alice!"`)?

> Answer: Return a plain string like `f"Hello, {name}!"`. The function accepts a name parameter.

---

### Q3: Test framework

Which test file/class contains the failing tests, so the fix can be verified against the exact assertions?

> Answer: `test_greet.py` using pytest. Tests assert that `greet("World")` returns `"Hello, World!"`.

---

### Q4: Scope of change

Should only the `print` → `return` fix be made, or are there related issues (e.g., missing test coverage, other functions with the same pattern) that should be addressed in the same pass?

- [x] Fix only
- [ ] Fix + audit similar functions
- [ ] Fix + expand test coverage
- [ ] No preference

> Notes: Minimal fix only — change `print(f"Hello, {name}!")` to `return f"Hello, {name}!"`.

---

- [x] All questions answered (check when complete)
