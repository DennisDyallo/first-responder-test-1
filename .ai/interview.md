# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Language and File Location

Which file contains the `greet()` function, and what language is it written in? The repo appears to be primarily C#/.NET, but a `greet` function with `print` suggests Python.

> Answer: The greet() function is in a Python file (greet.py or similar) at the root of the repository. It is written in Python.

---

### Q2: Expected Return Value

What should `greet()` return — a formatted string like `"Hello, {name}!"`, a plain `"Hello"`, or something else?

> Answer: It should return a formatted string like "Hello, {name}!" where name is the argument passed to the function.

---

### Q3: Test Framework

Which test framework are the failing tests using, and should the fix just make existing tests pass or are new tests needed?

- [ ] xUnit
- [ ] NUnit
- [ ] MSTest
- [x] pytest
- [ ] unittest
- [ ] Jest
- [ ] No preference

> Notes: Just make the existing tests pass. No new tests needed.

---

### Q4: Scope of Change

Is this fix limited to changing `print` to `return`, or are there additional behaviors (e.g., encoding, locale, argument handling) the tests are asserting that also need to be addressed?

> Answer: The fix is limited to changing `print` to `return`. No additional behavior changes are needed.

---

### Q5: Deployment Impact

Does this bug affect any running service endpoint (e.g., a `/greet` HTTP route), or is `greet()` purely an internal/library function with no deployed surface to update?

> Answer: greet() is a purely internal/library function with no deployed service endpoint. No deployment changes needed.

---

- [x] All questions answered (check when complete)
