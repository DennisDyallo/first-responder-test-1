# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Language and File Location

Which file contains the `greet()` function, and what language is it written in? The repo appears to be a .NET/C# project, but `print` suggests Python or another language.

- [x] Python
- [ ] JavaScript/TypeScript
- [ ] C#
- [ ] Other
- [ ] No preference

> Notes: greet.py, single occurrence.

---

### Q2: Function Signature and Return Type

What should `greet()` return — a plain string (e.g. `"Hello, world!"`), a formatted greeting with a name parameter, or something else?

> Answer: Return f"Hello, {name}!" — accepts a name parameter.

---

### Q3: Test Framework and Existing Tests

Where are the failing tests located, and what exactly do they assert? Knowing the expected return value from the tests will make the fix unambiguous.

> Answer: test_greet.py, pytest. Asserts greet("World") == "Hello, World!".

---

### Q4: Scope of Fix

Should this fix only correct `print` → `return`, or are there other related functions in the same file that have the same pattern and should be fixed together?

- [x] Fix only greet()
- [ ] Fix all similar print-instead-of-return bugs in the file
- [ ] No preference

> Notes: Minimal fix only.

---

### Q5: Deploykit Impact

Does this bug fix require any changes to `deploykit.yaml` (new egress hosts, secrets, infrastructure)? Or is it purely a logic fix with no infrastructure implications?

- [x] Logic fix only (no deploykit changes)
- [ ] Deploykit update required
- [ ] No preference

> Notes: Pure logic fix.

---

- [x] All questions answered (check when complete)
