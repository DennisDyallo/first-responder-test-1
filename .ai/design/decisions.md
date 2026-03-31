# Technical Decisions

## ADR-001: Fix `greet()` to return instead of print

**Status:** Accepted

**Context:**
The `greet(name)` function uses `print()` to output the greeting, which means it returns `None`. This violates its docstring contract (`"""Return a greeting string..."""`) and makes the function unusable as a composable building block — callers cannot capture, transform, or test the output.

The `__main__` block compounds the issue: `print(greet("World"))` prints the greeting via `print()` inside `greet`, then prints `None` (the return value).

**Decision:**
Change `print(f"Hello, {name}!")` to `return f"Hello, {name}!")` on line 3 of `greet.py`. No other code changes required.

**Rationale:**
- **Smallest correct fix.** One keyword change (`print` → `return`) resolves the bug without altering the function signature, module structure, or caller interface.
- **Existing tests validate the fix.** `test_greet.py` already asserts `greet("Alice") == "Hello, Alice!"` — these tests currently fail and will pass after the change, providing immediate regression coverage.
- **`__main__` block requires no change.** `print(greet("World"))` already wraps the call in `print()`, so after the fix it correctly prints the returned string exactly once.

**Alternatives considered:**

| Alternative | Rejected because |
|-------------|-----------------|
| Return *and* print inside `greet()` | Side effects in a utility function make testing harder and produce double output in the `__main__` block. |
| Add a `silent` parameter to toggle print vs return | Over-engineering for a single-purpose function; violates YAGNI. |
| Rewrite as a class or module with logging | No justification for added complexity; the function's scope is one formatted string. |

---

## ADR-002: No changes to `deploykit.yaml`

**Status:** Accepted

**Context:**
The repo is configured for Yubico infra-deploykit with a component definition, health check, and empty egress list.

**Decision:**
Leave `deploykit.yaml` unchanged.

**Rationale:**
The fix is a pure in-memory string operation. It introduces no:
- External network calls (no new `egressFQDNs`)
- Database or storage requirements
- New secrets or environment variables
- Additional components or services

Modifying deployment config for a logic-only fix would create unnecessary diff noise and risk misconfiguration.

---

## ADR-003: No new dependencies or tooling

**Status:** Accepted

**Context:**
The module uses only Python built-in f-string formatting. Tests use pytest conventions (function naming, bare `assert`) without importing the framework.

**Decision:**
Keep the implementation dependency-free. Do not add type-checking tools, linters, or test framework imports.

**Rationale:**
- **Zero dependencies = zero supply chain risk.** Appropriate for a utility this simple.
- **pytest discovery works without imports.** Files named `test_*.py` with `test_` functions are discovered automatically.
- **Type hints are already absent** in the existing code; adding them for a one-line fix would be scope creep.

**Trade-offs:**
- No runtime type validation on the `name` parameter — acceptable because Python's f-strings handle any type via `__str__`, and adding validation would be speculative defensive coding.
