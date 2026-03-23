# Technical Decisions: greet() Bug Fix

## ADR-001: Return Value Instead of Print Side Effect

**Status:** Accepted

**Context:**
The `greet(name)` function uses `print()` to output the greeting string directly to stdout. This means the function returns `None`, making the result unusable by callers. The `__main__` block compounds the problem: `print(greet("World"))` first prints the greeting (side effect inside `greet`), then prints `None` (the actual return value).

**Decision:**
Replace `print()` with `return` inside `greet()`, converting it from an effectful procedure into a pure function.

**Rationale:**
- **Composability:** Callers can use the greeting in string operations, pass it to other functions, or store it — not possible when the function returns `None`.
- **Testability:** Pure functions are directly assertable via return value. Testing a `print`-based function requires capturing stdout, which adds complexity for no benefit.
- **Single Responsibility:** Formatting a string and displaying it are separate concerns. The function should format; the caller decides what to do with the result.
- **Bug elimination:** The double-output problem in `__main__` (`print(greet(...))`) disappears naturally.

**Trade-offs:**
- Any caller that relied on `greet()` printing directly will need to wrap the call in `print()`. In this codebase, the only caller is the `__main__` block, which already uses `print(greet(...))` — so this is a net fix, not a breaking change.

**Alternatives rejected:**
- *Keep `print()` and add a `return` alongside it:* Would preserve the side effect, leaving the function impure and causing double-output in `__main__`. Violates separation of concerns.
- *Add a `silent` parameter to toggle printing:* Over-engineered for a single-function module. Adds API surface for no real use case.

---

## ADR-002: Default Greeting for Missing Input

**Status:** Accepted

**Context:**
When called with `None` or an empty string, the current implementation produces malformed output: `"Hello, None!"` or `"Hello, !"`. Neither is a reasonable greeting.

**Decision:**
Guard against `None` and empty string inputs by returning `"Hello!"` (no name) as the default greeting.

**Rationale:**
- **Graceful degradation:** A function that accepts a name parameter should handle the absence of a name without producing nonsensical output.
- **No exceptions for recoverable cases:** Raising `ValueError` on empty input would force every caller to handle an exception for a case that has an obvious correct output. The function can do something reasonable, so it should.
- **Consistent return type:** Always returns a well-formed `str`, regardless of input quality.

**Trade-offs:**
- Silently correcting bad input means callers won't know they passed `None`. For a greeting function, this is acceptable — there is no data integrity concern.
- Adds a conditional check (minor complexity) to a one-line function.

**Alternatives rejected:**
- *Raise `ValueError` on `None`/empty:* Shifts error handling to every call site. Disproportionate for a greeting formatter.
- *Return `"Hello, !"` as-is:* Produces visibly broken output. Not a defensible default.
- *Use a default parameter `name="World"`:* Masks the distinction between "no name provided" and "name is World". The design calls for `"Hello!"` without a name, not a hardcoded substitute name.

---

## ADR-003: No External Test Framework Dependency

**Status:** Accepted

**Context:**
The test file uses plain `assert` statements rather than a test framework like `unittest` or a third-party library.

**Decision:**
Keep tests as plain `assert` statements, runnable via `pytest` autodiscovery or direct execution.

**Rationale:**
- **Zero dependencies:** No `pip install` step required. The tests run with any Python 3 interpreter.
- **Sufficient for scope:** The function under test is a single pure function. `assert` statements provide clear pass/fail semantics without ceremony.
- **pytest compatible:** `pytest` discovers and runs `assert`-based tests natively, so upgrading the test runner later requires no test rewrites.

**Alternatives rejected:**
- *`unittest.TestCase`:* Adds boilerplate (class, method naming conventions, `self.assertEqual`) with no benefit for four assertions.
- *`hypothesis` property-based testing:* Interesting for string-handling functions in general, but overkill for a fixed-format greeting with two code paths.
