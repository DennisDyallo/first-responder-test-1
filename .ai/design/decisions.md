# Technical Decisions

## ADR-001: Replace `print()` with `return` in `greet()`

**Status:** Accepted

**Context:**
The `greet(name)` function in `greet.py` uses `print()` to output the greeting string. This causes two problems:

1. The function returns `None` implicitly, making it impossible for callers to use the greeting value programmatically.
2. Both tests in `test_greet.py` fail because they assert against the return value, which is `None`.

**Decision:**
Change `print(f"Hello, {name}!")` to `return f"Hello, {name}!")` on line 3 of `greet.py`. This is a single-line fix with no other code changes required.

**Rationale:**
- A function named `greet()` with a docstring stating "Return a greeting string" should return the string, not print it. The `print()` call violates the function's own contract.
- Returning the value gives callers control over what to do with it — print it, pass it to another function, store it, or assert against it in tests.
- The `__main__` block already wraps `greet()` in `print()`, which is the correct place for stdout output. After the fix, `print(greet("World"))` will print `"Hello, World!"` as intended.

**Trade-offs considered:**

| Option | Pros | Cons |
|--------|------|------|
| **A: Replace `print` with `return`** (chosen) | Fixes tests, matches docstring contract, composable | `greet()` no longer has a side effect (this is a pro, not a con) |
| **B: Do both `print` and `return`** | Tests pass, preserves stdout output | Violates single-responsibility; callers who don't want stdout output can't suppress it; the `__main__` block would double-print |
| **C: Change tests to capture stdout** | No change to `greet.py` | Tests become fragile (coupled to stdout), function remains non-composable, docstring is wrong |

**Alternatives rejected:**
- **Option B** was rejected because dual print-and-return creates an unavoidable side effect. Any caller importing `greet` would get unwanted stdout output. The `__main__` block demonstrates the intended usage pattern: the caller decides whether to print.
- **Option C** was rejected because it would require `capsys` or `io.StringIO` fixtures, making tests more complex to solve a problem that shouldn't exist. It also leaves the function's docstring ("Return a greeting string") inaccurate.

---

## ADR-002: No deployment configuration changes required

**Status:** Accepted

**Context:**
The fix is a one-line change to pure Python logic with no new dependencies, no external network calls, and no infrastructure requirements.

**Decision:**
Do not modify `deploykit.yaml` or `.github/workflows/deploy.yaml`.

**Rationale:**
- No new `egressFQDNs` — the function makes no network calls.
- No database or object storage — the function is stateless.
- No new secrets — the function has no authentication needs.
- No new environment variables — the function takes a simple string parameter.
- The existing deployment configuration is correct and complete for this application.

---

## ADR-003: No new dependencies or framework adoption

**Status:** Accepted

**Context:**
The project is a single pure-Python function with pytest-based tests. There is no web framework, no HTTP server, and no external library usage.

**Decision:**
Keep the project dependency-free. Do not introduce any packages, frameworks, or tooling beyond what already exists (Python standard library + pytest).

**Rationale:**
- The function is a pure string transformation: `name → "Hello, {name}!"`. No framework adds value here.
- Zero dependencies means zero supply chain risk, zero version conflicts, and zero deployment complexity.
- pytest is already the implicit test runner (test files use `assert` statements with `test_` naming conventions), and requires no configuration.
