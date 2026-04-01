# Technical Decisions: greet() Bug Fix

## ADR-001: Fix greet() to return instead of print

**Status:** Accepted  
**Date:** 2026-04-02

### Context

The `greet(name)` function uses `print(f"Hello, {name}!")` instead of returning the string. All pytest tests fail because the function returns `None`, which does not match the expected string `"Hello, World!"`.

### Decision

Change the single line in `greet.py` from `print(...)` to `return ...`.

```python
# Before
def greet(name):
    print(f"Hello, {name}!")

# After
def greet(name):
    return f"Hello, {name}!"
```

### Rationale

- The function signature implies a pure string transformation: input name → output greeting. Side effects (printing) violate this contract.
- `return` makes the function testable, composable, and usable in any context (HTTP response, logging, UI). `print` hard-codes stdout as the only output channel.
- Tests assert on return value. `print` produces `None` as the return value, making every assertion fail by definition.

### Trade-offs

| Option | Pro | Con |
|--------|-----|-----|
| `return` (chosen) | Testable, composable, correct | Callers that relied on side-effect printing must call `print(greet(name))` explicitly |
| Keep `print`, fix tests | No code change to greet.py | Tests would be asserting on stdout capture, not return value — fragile and non-standard |
| Add both `print` and `return` | Backward compatible for stdout consumers | Side effects in a pure function are a code smell; doubles the surface area |

### Alternatives Rejected

**Mock stdout in tests:** Use `capsys` or `monkeypatch` to capture stdout and assert on printed output. Rejected because it inverts the correct abstraction — tests should assert on the function's return value, not its side effects. This would make the test suite brittle and misleading.

**Wrap greet() in a separate print_greet() function:** Keep the broken `greet()` as-is and add a new `print_greet()` that calls `print(greet(...))`. Rejected because it introduces unnecessary indirection for a trivial bug fix, and the existing tests target `greet()` by name.

**Rename the function:** Rename to `print_greeting()` to match behavior. Rejected because the function's intent is clearly to produce a greeting string, not to print it. The name `greet` is correct; the implementation was wrong.

---

## ADR-002: No infrastructure changes required

**Status:** Accepted  
**Date:** 2026-04-02

### Context

The deployment target is Yubico infra-deploykit. `deploykit.yaml` and `.github/workflows/deploy.yaml` exist and are correctly structured.

### Decision

No changes to `deploykit.yaml` or `.github/workflows/deploy.yaml`.

### Rationale

The fix is a one-line change to a pure Python function with no external calls, no I/O, no new dependencies, and no new services. None of the deploykit change triggers apply:

- No new `egressFQDNs` — the function makes no network calls.
- No database — no Postgres dependency introduced.
- No object storage — no bucket needed.
- No new secrets — no credentials required.
- No new env vars — no runtime configuration added.
- No new components — single-process, single-file scope.

### Trade-offs

Touching deployment config for a pure logic fix would introduce unnecessary risk of misconfiguration with zero benefit.
