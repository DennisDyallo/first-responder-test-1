# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Scope of Fix

The bug is clear (change `print` to `return` in `greet()`), but should I also add or update unit tests to prevent regression, or just fix the function and verify existing tests pass?

- [x] Fix only and verify existing tests pass
- [ ] Fix and add/update tests if coverage is lacking
- [ ] No preference

> Notes:

---

### Q2: Return Type

What should `greet()` return — a plain string, or is there a specific format/type expected by the callers and tests?

- [x] Plain string
- [ ] Formatted string with specific template
- [ ] Other type
- [ ] No preference

> Notes:

---

### Q3: Deployment Relevance

This appears to be a simple function-level bug fix. The repo has `deploykit.yaml` and deploy workflow already in place. Should I assume no deployment config changes are needed, or does greet() feed into a `/health` or API endpoint that I should verify?

- [x] No deployment changes needed
- [ ] Verify endpoint integration
- [ ] No preference

> Notes:

---

### Q4: Language Confirmation

The repo root suggests a .NET/C# project, but `greet()` with `print` sounds like Python. Which language contains the bug, and where is the file located?

- [x] Python
- [ ] C#
- [ ] Other
- [ ] No preference

> Notes:

---

- [x] All questions answered (check when complete)
