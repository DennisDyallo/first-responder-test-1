# Technical Decisions Record

## ADR-1: Fix `greet()` to Return Instead of Print

**Status:** Accepted

**Context:** The `greet()` function's docstring states "Return a greeting string" but the implementation calls `print()`, which outputs to stdout and implicitly returns `None`. This breaks any caller expecting a string value — including the existing test suite and the `__main__` block, which currently prints `None` on its second line.

**Decision:** Replace `print(f"Hello, {name}!")` with `return f"Hello, {name}!"`.

**Rationale:** The function's contract (docstring, tests, callers) expects a return value. The fix aligns the implementation with the contract. The `__main__` block already wraps the call in `print()`, so it will correctly output the greeting once `greet()` returns the string.

**Trade-offs:**
- Any code that relied on the side-effect of `greet()` printing directly will need to wrap calls in `print()`. This is the correct pattern — pure functions that return values are composable; functions that print are not.

---

## ADR-2: FastAPI as the HTTP Framework

**Status:** Accepted

**Context:** The application needs an HTTP layer to serve the greeting function as a web service behind deploykit. Options considered: Flask, FastAPI, bare ASGI, stdlib `http.server`.

**Decision:** Use FastAPI with uvicorn.

**Rationale:**
- **Minimal boilerplate** — a two-endpoint app (greeting + health) needs roughly 15 lines of code.
- **Path parameter extraction** — `GET /greet/{name}` maps directly to a function argument with no manual parsing.
- **Async-native** — uvicorn provides a production-grade ASGI server out of the box, suitable for containerized deployment.
- **Auto-generated OpenAPI docs** — useful for debugging and integration, available at `/docs` with zero configuration.

**Alternatives rejected:**
| Alternative | Reason rejected |
|-------------|----------------|
| Flask | WSGI-based, requires gunicorn as a separate production server. More moving parts for no benefit at this scale. |
| Bare ASGI | Too low-level for even a trivial app. Manual request parsing, no path routing. |
| `http.server` | Stdlib, but single-threaded, no routing, not production-grade. |

**Trade-offs:**
- FastAPI + uvicorn adds ~30MB to the container image. Acceptable given the `python:3.12-slim` base is already ~120MB.
- Introduces two pip dependencies (`fastapi`, `uvicorn[standard]`). For a service that will be deployed and maintained, this is justified over a zero-dependency approach.

---

## ADR-3: Single-Container, No-Infrastructure Deployment

**Status:** Accepted

**Context:** Deploykit supports databases (Cloud SQL), object storage (GCS), secrets (Secret Manager), and multi-component architectures. This application is a stateless greeting service.

**Decision:** Deploy as a single container with no infrastructure resources. No database, no bucket, no secrets, no egress allowlist.

**Rationale:**
- The application is a pure function wrapped in HTTP. It has no state to persist, no external services to call, and no credentials to manage.
- Every infrastructure component adds operational surface area: connection pooling, IAM bindings, backup policies, migration scripts. None of this is warranted for a stateless string formatter.
- The deploykit manifest stays minimal, reducing misconfiguration risk.

**Alternatives rejected:**
| Alternative | Reason rejected |
|-------------|----------------|
| Add a database for greeting history | Over-engineering. No requirement exists for persistence. |
| Add Redis/Valkey for caching | Caching a string concatenation is slower than computing it. |
| Multi-component with separate worker | Single endpoint, no async work to offload. |

---

## ADR-4: `python:3.12-slim` Base Image

**Status:** Accepted

**Context:** The existing codebase is Python. The container needs a Python runtime.

**Decision:** Use `python:3.12-slim` as the Dockerfile base image.

**Rationale:**
- Matches the language of the existing `greet.py`.
- `slim` variant is ~120MB vs ~900MB for the full image, reducing build time, pull time, and attack surface.
- Python 3.12 is a current stable release with active security support.

**Alternatives rejected:**
| Alternative | Reason rejected |
|-------------|----------------|
| `python:3.12` (full) | 7x larger for no benefit. This app doesn't need gcc, make, or development headers. |
| `python:3.12-alpine` | Smaller (~50MB) but uses musl libc, which can cause subtle compatibility issues with some pip packages. The ~70MB savings isn't worth the debugging risk. |
| Distroless | No shell access for debugging. Premature optimization for a test/platform service. |

---

## ADR-5: Health Check at `/health`

**Status:** Accepted

**Context:** Deploykit requires a health check endpoint returning HTTP 200 for any component with a public subdomain. This is a hard requirement, not a design choice.

**Decision:** Implement `GET /health` returning `{"status": "ok"}` with HTTP 200.

**Rationale:**
- Satisfies the deploykit health check requirement.
- A JSON body (vs empty 200) provides diagnostic value when curling the endpoint manually.
- No downstream dependencies to check — the app is stateless, so liveness and readiness are equivalent. A simple 200 is honest; a complex health check would be misleading for a service with no dependencies.

---

## ADR-6: No Type Annotations on `greet()`

**Status:** Accepted

**Context:** The existing `greet.py` does not use type hints. Adding `greet(name: str) -> str` would improve clarity.

**Decision:** Keep the function signature unchanged beyond the bug fix. The `app.py` HTTP layer uses type hints (FastAPI requires them for path parameters), but the core function is modified minimally.

**Rationale:**
- The task is to fix a bug, not refactor. Adding type hints, docstring changes, or stylistic improvements to `greet.py` conflates a fix with a refactor.
- The existing tests validate behavior, not types. The fix should be the smallest change that makes the tests pass.

**Trade-off:** The codebase has inconsistent type annotation style between `greet.py` and `app.py`. This is acceptable — they serve different roles (library function vs HTTP handler), and consistency can be addressed in a separate change if desired.

---

## ADR-7: Read-Only Filesystem Compliance

**Status:** Accepted

**Context:** Deploykit enforces a read-only filesystem. Only `/tmp` is writable (RAM-backed, ephemeral).

**Decision:** The application performs no disk writes. No logging to files, no temp files, no caching to disk.

**Rationale:**
- The application is a pure function — input in, output out, no side effects.
- Uvicorn logs to stdout/stderr by default, which is the correct pattern for containerized services (logs are collected by the platform's log aggregator).
- No configuration files are written at runtime. FastAPI reads no local state.

**Trade-off:** If future requirements add file-based operations (e.g., caching, uploads), they must target `/tmp` and handle ephemeral storage semantics. This constraint is inherited from the platform, not a design choice.
