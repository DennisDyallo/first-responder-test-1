# Technical Decisions

## ADR-1: Fix greet() to return instead of print

**Status:** Accepted

**Context:** The `greet()` function in `greet.py` uses `print()` to output the greeting, making it unusable as a composable function — callers cannot capture, transform, or serve the result. The existing tests (`test_greet.py`) already assert on a return value, confirming the intended contract.

**Decision:** Replace `print(f"Hello, {name}!")` with `return f"Hello, {name}!")`. No signature change, no new parameters.

**Trade-offs:**
- The `if __name__ == "__main__"` block calls `print(greet("World"))`, which currently prints `None` (the return of `print()`). After the fix, it will correctly print `"Hello, World!"`.
- No backward compatibility concern — the function was broken, not relied upon in its broken form.

**Alternatives rejected:**
- Returning *and* printing (doing both): Violates single-responsibility. Side effects in a pure function make testing harder and would print to stdout on every HTTP request in production.
- Adding a `return_string=True` flag: Over-engineering for a one-line function. The correct behavior is unambiguous.

---

## ADR-2: Flask as the HTTP framework

**Status:** Accepted

**Context:** The app needs an HTTP layer to expose `greet()` as an endpoint and satisfy deploykit's `/health` check. The codebase is Python with no existing web framework.

**Decision:** Use Flask with Gunicorn as the production WSGI server.

**Trade-offs:**
- Flask adds a dependency, but it is minimal (~2MB) and well-understood.
- Gunicorn is required because Flask's dev server is not production-grade (single-threaded, no graceful shutdown).

**Alternatives rejected:**
- **FastAPI + Uvicorn:** Async capabilities are unnecessary for a stateless string-return endpoint. FastAPI's auto-generated OpenAPI docs are useful but overkill here. Adds `pydantic` and `uvicorn` as transitive dependencies for no benefit.
- **No framework (raw `http.server`):** No routing, no graceful error handling, no production server integration. Would require more code than using Flask.
- **Django:** Massive overhead for a single-endpoint service. ORM, admin, middleware stack — none of it needed.

---

## ADR-3: No changes to deploykit.yaml

**Status:** Accepted

**Context:** `deploykit.yaml` is pre-configured with the correct app name, team, subdomain, port (8080), and health check path (`/health`). The task requires evaluating whether code changes necessitate deploykit updates.

**Decision:** Leave `deploykit.yaml` unchanged.

**Rationale:**
- No external HTTP calls → `egressFQDNs: []` stays empty.
- No database → no `infrastructure.database` or `sqlProxy`.
- No object storage → no `infrastructure.bucket`.
- No secrets → no `infrastructure.secrets`.
- No additional environment variables beyond what deploykit injects automatically.
- Single component → no additional entries needed.
- Default Dockerfile location (`.`) → no custom `dockerfile` path.

**Risk:** If a future iteration adds external API calls or persistence, `deploykit.yaml` must be updated at that time. This is a conscious deferral, not an oversight.

---

## ADR-4: python:3.12-slim as the container base image

**Status:** Accepted

**Context:** A Dockerfile is needed for deploykit deployment. The image must be compatible with a read-only filesystem and run on port 8080.

**Decision:** Use `python:3.12-slim` as the base image. Install dependencies via `pip` with `--no-cache-dir`. Run Gunicorn binding to `0.0.0.0:8080`.

**Trade-offs:**
- `slim` variant (~50MB) balances size and usability. Includes enough OS tooling for pip installs without the full Debian package set.
- Gunicorn writes no files to disk by default, satisfying the read-only filesystem constraint. If access logging is needed later, logs go to stdout (container standard).

**Alternatives rejected:**
- **python:3.12-alpine:** Smaller image (~17MB), but musl libc causes subtle compatibility issues with some Python packages. Not worth the risk for ~33MB savings.
- **Distroless:** No shell access for debugging. Premature optimization for a test service.
- **Multi-stage build:** Unnecessary — there is no compile step. `pip install` in a single stage is sufficient.

---

## ADR-5: No database, no external services

**Status:** Accepted

**Context:** The `greet()` function is a pure string transformation. Deploykit supports Postgres (via Cloud SQL Auth Proxy), object storage, and secrets.

**Decision:** Use none of them. The app is fully stateless.

**Rationale:** Adding infrastructure for a function that takes a string and returns a string would be wrong. The simplest architecture that satisfies the requirements is the correct one.

---

## ADR-6: Plain text response format for /greet

**Status:** Accepted

**Context:** The `/greet` endpoint returns a greeting string. It could return plain text or JSON.

**Decision:** Return the greeting as a plain text response (`text/plain`). The `/health` endpoint returns JSON (`{"status": "ok"}`) to follow deploykit health check conventions.

**Trade-offs:**
- Plain text is the natural representation of a greeting string. Wrapping it in JSON (`{"greeting": "Hello, Alice!"}`) adds parsing overhead for no benefit.
- If the API evolves to return structured data (e.g., greeting + timestamp + locale), migrating to JSON is trivial.

**Alternatives rejected:**
- **JSON for everything:** Consistent but unnecessary. The endpoint returns a single string, not structured data.
- **HTML:** The service is an API, not a web page.
