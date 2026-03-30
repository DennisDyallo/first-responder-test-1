# Design Overview

## 1. Overview

A minimal greeting microservice that exposes a `greet(name)` function as an HTTP endpoint via Flask. The core bug fix changes `greet()` from printing to returning the greeting string. The app is packaged for deployment on Yubico's infra-deploykit platform.

## 2. Architecture

```
Client (HTTP)
    │
    ▼
┌──────────────────────┐
│   Flask App (app.py) │  port 8080
│                      │
│  GET /health  → 200  │
│  GET /greet?name=X   │──▶ greet(name) ──▶ "Hello, X!"
│                      │
└──────────────────────┘
    │
    ▼
deploykit.yaml ──▶ Yubico infra-deploykit (GKE)
```

Single-component architecture. No database, no external egress, no secrets. The app is a stateless HTTP service behind deploykit's ingress.

## 3. Key Components

| Component | File | Responsibility |
|-----------|------|----------------|
| **Greeting logic** | `greet.py` | Pure function: `greet(name) -> str`. Returns `"Hello, {name}!"`. Bug fix: change `print()` to `return`. |
| **HTTP layer** | `app.py` (new) | Flask application. Mounts `/health` (200 OK) and `/greet` (calls `greet()`). Binds to port 8080. |
| **Tests** | `test_greet.py` | pytest unit tests verifying `greet()` returns the correct string. |
| **Dockerfile** | `Dockerfile` (new) | `python:3.12-slim` base. Installs dependencies, runs Gunicorn on port 8080. Read-only FS compatible. |
| **Deployment config** | `deploykit.yaml` | Already exists. No changes needed — no egress, no DB, no secrets, no extra env vars. |
| **CI/CD** | `.github/workflows/deploy.yaml` | Already exists. Triggers deploykit on push to main. Do not modify. |
| **Documentation** | `README.md` (new) | Local dev instructions, endpoints, deployment info. |

## 4. Data Flow

### Request: `GET /greet?name=Alice`

1. HTTP request arrives at Flask app on port 8080
2. `app.py` route handler extracts `name` query parameter (defaults to `"World"`)
3. Calls `greet(name)` from `greet.py`
4. `greet()` returns `"Hello, Alice!"`
5. Flask returns HTTP 200 with the greeting string as plain text or JSON

### Request: `GET /health`

1. HTTP request arrives at Flask app on port 8080
2. Returns HTTP 200 with `{"status": "ok"}` (satisfies deploykit health check requirement)

## 5. Technology Choices

| Choice | Rationale |
|--------|-----------|
| **Python 3.12** | Matches existing `greet.py`. Slim image keeps container small. |
| **Flask** | Lightweight, minimal overhead for a single-endpoint service. Selected per interview answer. |
| **Gunicorn** | Production WSGI server for Flask. Handles concurrency, required for deploykit (no `flask run` in prod). |
| **pytest** | Already used in `test_greet.py`. Standard Python test runner. |
| **python:3.12-slim** | Small base image (~50MB). No unnecessary OS packages. Deploykit compatible. |
| **No database** | Pure stateless function — no persistence needed. |
| **No egress** | App makes no outbound network calls. `egressFQDNs: []` stays empty. |

## 6. Files to Create/Modify

| Action | File | Change |
|--------|------|--------|
| **Fix** | `greet.py` | Replace `print(f"Hello, {name}!")` with `return f"Hello, {name}!"` |
| **Create** | `app.py` | Flask app with `/health` and `/greet` endpoints, port 8080 |
| **Create** | `requirements.txt` | `flask` and `gunicorn` |
| **Create** | `Dockerfile` | `python:3.12-slim`, install deps, run gunicorn on 8080 |
| **Create** | `README.md` | Usage, endpoints, deployment docs |
| **No change** | `deploykit.yaml` | Already correct — no new infra needed |
| **No change** | `.github/workflows/deploy.yaml` | Already correct |
| **No change** | `test_greet.py` | Already tests the correct behavior (return, not print) |

## 7. Deployment Constraints Checklist

- [x] Single HTTP port (8080)
- [x] `GET /health` returns 200
- [x] Read-only filesystem (no disk writes outside `/tmp`)
- [x] No external egress required
- [x] No secrets required
- [x] No database required
- [x] No config maps needed
- [x] `deploykit.yaml` preserves existing `name`, `team`, `subdomain`
