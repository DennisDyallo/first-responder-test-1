# Technical Decisions

## ADR-001: Fix greet() to return instead of print

**Status:** Accepted  
**Date:** 2026-04-02

### Context

The `greet()` function uses `print()` to output the greeting string. This causes the test suite to fail because `print()` returns `None`, not the expected string value. The function signature implies a return value; callers expect a string they can use programmatically.

### Decision

Change the implementation from:

```python
print(f"Hello, {name}!")
```

to:

```python
return f"Hello, {name}!")
```

### Rationale

- A function named `greet()` that accepts a `name` parameter is a data transformation: string in, string out. Side effects (I/O) are the caller's responsibility.
- Tests asserting on the return value represent the correct contract. The implementation must match the contract, not the other way around.
- `return` makes the function composable and testable. `print()` produces an untestable side effect with no value.

### Trade-offs

| Option | Pro | Con |
|--------|-----|-----|
| `return f"Hello, {name}!"` | Testable, composable, idiomatic | Caller must print if output is desired |
| `print(f"Hello, {name}!")` | Immediately visible output | Returns `None`, breaks any caller expecting a string |
| Both print and return | Backwards-compatible | Side effect in a utility function is unexpected; complicates testing |

### Alternatives Rejected

**Keep `print()`, fix the tests to not assert on return value:** Rejected. Tests are correct — they express the intended contract. Changing tests to match a broken implementation inverts the purpose of testing.

**Add `return` alongside `print()`:** Rejected. A utility function should not have side effects. Callers who want console output can call `print(greet(name))`. Mixing I/O into the function violates single responsibility and makes the function harder to use in non-console contexts.

### Consequences

- All existing tests pass without modification.
- No changes to call sites that only need the string value.
- Call sites that relied on `greet()` for console output must wrap with `print()`. Given this is a minimal utility with a test suite asserting on return value, no such call sites are expected to exist.
- No deploykit, infrastructure, or dependency changes required.
