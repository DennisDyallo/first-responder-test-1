# Technical Decisions

## ADR-001: Fix `greet()` to Return Instead of Print

**Status:** Accepted

**Context:**
`greet(name)` calls `print(f"Hello, {name}!")` instead of returning the string. All callers expecting a return value receive `None`. Tests fail.

**Decision:**
Replace `print(f"Hello, {name}!")` with `return f"Hello, {name}!"`.

**Rationale:**
A function named `greet()` that accepts a name and produces a greeting string is a pure computation. Side effects (I/O) belong at the call site, not inside the function. This is the single-responsibility principle: `greet()` computes, the caller decides what to do with the result.

**Trade-offs:**
- The CLI entry point (`__main__` block) must explicitly call `print(greet(...))` — this is correct and already the intended pattern.
- No behavioural change for CLI users; identical output.
- Tests that assert on the return value now pass.

**Alternatives Rejected:**

| Alternative | Reason Rejected |
|-------------|----------------|
| Keep `print()`, fix tests to capture stdout | Tests would be fragile (stdout capture), and callers that need the string for further processing would still receive `None`. Wrong abstraction. |
| Add a `return` after the `print()` | Redundant I/O side effect inside a pure function. `greet()` should not own the printing concern. |
| Rename to `print_greet()` and add a separate `greet()` | Unnecessary duplication. The existing name `greet()` is already correct for a function that returns a string. |

---

## ADR-002: No Infrastructure Changes Required

**Status:** Accepted

**Context:**
The deployment target is Yubico infra-deploykit. `deploykit.yaml` and `.github/workflows/deploy.yaml` already exist.

**Decision:**
`deploykit.yaml` is left unchanged. No new egress FQDNs, no database, no object storage, no secrets, no additional components.

**Rationale:**
The fix is a pure in-process logic change. `greet()` makes no network calls, reads no files, writes no state. There are no new external dependencies to declare.

**Alternatives Rejected:**

| Alternative | Reason Rejected |
|-------------|----------------|
| Regenerate `deploykit.yaml` from scratch | Explicitly prohibited by deployment instructions; existing file is correct. |
| Add egress entries preemptively | No external hosts are called; speculative entries would be dead config. |

---

## ADR-003: Pytest as Test Runner

**Status:** Accepted (pre-existing)

**Context:**
`test_greet.py` uses pytest-style test functions (no class, no `unittest`).

**Decision:**
Retain pytest. No changes to the test framework.

**Rationale:**
pytest is the de facto standard for Python unit testing. The existing test structure is already correct — the tests fail only because `greet()` returns `None`. Once the return value is fixed, the tests pass without any changes to the test file.

**Alternatives Rejected:**

| Alternative | Reason Rejected |
|-------------|----------------|
| Rewrite tests to use `unittest` | No benefit; adds churn with zero correctness improvement. |
| Mock `print` and assert it was called | Couples tests to an implementation detail (I/O) rather than the contract (return value). |
