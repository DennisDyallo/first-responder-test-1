# Technical Decisions

## ADR-001: Replace `print()` with `return` in `greet()`

**Status:** Accepted

**Context:**
`greet(name)` was implemented using `print(f"Hello, {name}!")`, which writes to stdout and returns `None`. The test suite asserts on the return value of `greet()`, so every test fails with `AssertionError: None != "Hello, Dennis!"`.

**Decision:**
Replace the `print(...)` call with `return ...`.

**Rationale:**
A utility function in a library must communicate its result via return value, not stdout. Callers — including test assertions, web handlers, and other functions — cannot capture printed output. `print()` is appropriate for CLI scripts that own the output stream; `greet()` is a pure function that should have no I/O side effects.

**Trade-offs:**
- The fix removes the implicit side effect of writing to stdout. Any caller that relied on the print as a logging mechanism loses that output. This is the correct trade-off: callers can always `print(greet(name))` themselves if they need the output.

---

## ADR-002: Scope limited to single-line fix — no infrastructure changes

**Status:** Accepted

**Context:**
The deployment target is Yubico infra-deploykit. The question was whether the bug fix requires any changes to `deploykit.yaml`, `.github/workflows/deploy.yaml`, egress rules, secrets, or database/storage infrastructure.

**Decision:**
Make no changes to deployment configuration, infrastructure declarations, or CI/CD pipelines.

**Rationale:**
`greet()` is a pure in-process function with no external calls, no I/O, no database access, and no network egress. The fix does not introduce any new dependencies. The existing `deploykit.yaml` and workflow file remain correct as-is.

**Alternatives rejected:**
- Adding a logging integration to capture what `print()` was emitting — rejected as over-engineering. The caller decides whether to log or display the greeting.
- Wrapping the fix in a feature flag — rejected. There is no valid use case for the broken behavior; a flag would add complexity with zero benefit.

---

## ADR-003: No new tests required

**Status:** Accepted

**Context:**
The existing `test_greet.py` suite already asserts the correct return value. Once `return` replaces `print`, those tests pass without modification.

**Decision:**
Do not add, remove, or modify any tests.

**Rationale:**
The tests were written correctly from the start — they specify the intended contract. The production code was wrong, not the tests. Adding redundant tests would increase maintenance surface without increasing coverage or confidence.

**Trade-offs:**
- If edge cases (empty string, non-string input) are not covered by the existing suite, they remain uncovered after this fix. Expanding test coverage is a separate concern and out of scope for this bug fix.
