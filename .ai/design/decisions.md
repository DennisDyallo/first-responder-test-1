# Technical Decisions

## ADR-001: Fix `greet()` to Return Instead of Print

**Status:** Accepted

**Context:**
The `greet()` function calls `print()` internally, returning `None`. The `__main__` block already wraps the call in `print(greet("World"))`, which means the caller expects a string return value. The function's docstring also documents a return value, not a side effect.

**Decision:**
Change `greet()` to `return f"Hello, {name}!"` instead of calling `print()`.

**Rationale:**
- Functions should not own their output channel. A function named `greet()` is a pure computation — the caller decides what to do with the result.
- The existing `__main__` already expresses the correct intent: `print(greet("World"))`. The bug is that `greet()` ignores this contract.
- Returning a string makes the function testable without capturing stdout.

**Trade-offs:**
- No meaningful downside. Any caller that depended on the side-effect behaviour was already broken (they would have received `None`).

**Alternatives rejected:**
- Keeping `print()` and adding a `return` after it — produces the string but also prints unconditionally, coupling the function to stdout. Rejected: violates single responsibility.
- Adding a `silent=False` parameter to toggle printing — unnecessary complexity for a function this simple. Rejected: over-engineered.

---

## ADR-002: Minimal HTTP Server for `/health` Endpoint

**Status:** Accepted

**Context:**
Deploykit requires `GET /health → 200 OK` for liveness checks. The application logic is a single pure function. No web framework is otherwise needed.

**Decision:**
Add the smallest possible HTTP server (e.g. Python's `http.server` or a single-file FastAPI/Flask route) solely to satisfy the health check requirement.

**Rationale:**
- Introducing a full web framework (Django, FastAPI) would add dependency weight and operational surface with no functional benefit.
- The health endpoint carries no application logic — a static 200 response is sufficient.
- deploykit's constraint is the driver; the endpoint is infrastructure plumbing, not product code.

**Trade-offs:**
- A bare `http.server` implementation is not production-grade for high concurrency, but the health endpoint receives only periodic liveness pings — throughput is not a concern.
- If the app later grows to expose real API endpoints, the minimal server would need to be replaced. That is an acceptable future cost given the current scope.

**Alternatives rejected:**
- FastAPI — correct choice if the app had real routes, but adds `uvicorn` + `pydantic` for a single static response. Rejected: unjustified dependency.
- Flask — same concern as FastAPI at smaller scale. Rejected for the same reason.
- No server, rely on a sidecar — deploykit does not support sidecar injection for health checks. Rejected: not supported.

---

## ADR-003: No Database or Object Storage

**Status:** Accepted

**Context:**
The task is a single function fix. No persistent state is needed.

**Decision:**
`deploykit.yaml` remains with `infrastructure.database: false` and no bucket configured.

**Rationale:**
- Introducing infrastructure that the application does not use creates attack surface, cost, and operational burden.
- The greet function is stateless by design.

**Alternatives rejected:**
- Provisioning Postgres speculatively — rejected: YAGNI.

---

## ADR-004: pytest as the Test Runner

**Status:** Accepted

**Context:**
The fix must be verified by tests. Python's ecosystem offers several options.

**Decision:**
Use pytest with a test that asserts `greet("World") == "Hello, World!"`.

**Rationale:**
- pytest is the de facto standard for Python projects; minimal boilerplate, good error output.
- The test directly encodes the contract: `greet()` returns a string, not `None`, and the string has the correct format.
- Testing the return value (not stdout) is only possible after ADR-001 is applied — the two decisions are coupled.

**Alternatives rejected:**
- `unittest` — more verbose for simple assertions; no benefit here. Rejected: unnecessary ceremony.
- Capturing stdout and asserting on it — would test the wrong contract. Rejected: tests the side effect, not the function.
