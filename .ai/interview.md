# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Return Value Format

Should `greet()` return a plain string (e.g., `"Hello, Alice"`), or should it include any formatting like a newline character at the end?

- [x] Plain string
- [ ] String with trailing newline
- [ ] No preference

> Notes:

---

### Q2: Existing Callers

Are there any existing callers of `greet()` that rely on the current `print` behavior (i.e., expect it to output to stdout as a side effect)? If so, should those callers be updated to print the returned value themselves?

- [x] No existing callers to worry about
- [ ] Update callers to use print(greet(...))
- [ ] No preference

> Notes:

---

### Q3: Test Coverage

Should the fix include a unit test verifying that `greet()` returns the expected string, or is the one-line fix sufficient?

- [x] Add unit test
- [ ] Fix only
- [ ] No preference

> Notes:

---

### Q4: README Scope

The goal mentions generating a README.md — should it describe the project as a simple Python greeting utility, or is there broader context about what this repo is for that should be reflected?

- [x] Simple utility description
- [ ] Broader project context needed
- [ ] No preference

> Notes:

---

- [x] All questions answered (check when complete)
