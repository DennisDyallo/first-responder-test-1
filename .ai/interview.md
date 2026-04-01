# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Language and File Location

Which file contains the `greet()` function, and what language is it written in? Is this the only occurrence, or are there multiple `greet` functions across the codebase?

> Answer: It's in `greet.py`, Python. Only one occurrence.

---

### Q2: Expected Return Value

What should `greet()` return — a plain string like `"Hello, {name}"`, or a more structured value (e.g., dict, object)? Should it accept arguments (e.g., a name parameter)?

> Answer: Return a plain string like `f"Hello, {name}!"`. It already accepts a name parameter.

---

### Q3: Test Scope

Are there existing tests that need to pass, or do the tests also need to be written as part of this fix? If tests already exist, what do they assert?

> Answer: Existing tests in `test_greet.py` — they assert that `greet("World")` returns `"Hello, World!"`. Just make the existing tests pass.

---

### Q4: Side Effects

Should the function ever print to stdout (e.g., in a CLI context), or should all output responsibility be removed from `greet()` entirely and left to the caller?

> Answer: Remove printing from `greet()` entirely. The `__main__` block can call `print(greet(...))` if needed.

---

### Q5: Deployment Impact

This appears to be a pure logic fix with no infrastructure changes. Can we confirm no new external calls, storage, or secrets are introduced — meaning `deploykit.yaml` requires no modifications?

> Answer: Correct — pure logic fix, no infrastructure changes needed, `deploykit.yaml` does not need modification.

---

- [x] All questions answered (check when complete)
