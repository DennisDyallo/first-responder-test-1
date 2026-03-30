# Sprint 01 — Fix greet bug and deploy to Yubico infra-deploykit

## Sprint Goal

Fix the `greet()` function to return instead of print, wrap it in a FastAPI service with health check, and add all deployment files for Yubico infra-deploykit.

## Tasks

- [x] Fix greet bug and build FastAPI service with tests
  - [x] python-coder: Fix `greet()` in `greet.py` to return the greeting string instead of printing it. Create `app.py` with FastAPI exposing `GET /greet/{name}` (returns `{"greeting": "Hello, {name}!"}`) and `GET /health` (returns HTTP 200). Create `requirements.txt` with `fastapi` and `uvicorn[standard]`. Verify existing tests in `test_greet.py` pass, and add tests for the FastAPI endpoints (test `/greet/{name}` returns correct JSON, test `/health` returns 200)
  - [x] _reviewer: Validate `greet()` returns a string, existing tests pass, API endpoints respond correctly, and health check returns 200

- [x] ❌Add deployment configuration
  - [x] python-coder: Create `Dockerfile` using `python:3.12-slim` base image that installs dependencies from `requirements.txt`, copies app code, and runs uvicorn on port 8080 (read-only filesystem compatible, no disk writes). Create `deploykit.yaml` at repo root with app name `first-responder-test-1`, team `platform-test@yubico.com`, single component exposing port 8080, subdomain `first-responder-test-1`, health check at `/health`, no infrastructure (no database, bucket, secrets, or egress). Create `.github/workflows/deploy.yaml` with the standard deploykit reusable workflow
  - [x] _reviewer: Validate Dockerfile builds successfully, `deploykit.yaml` matches deploykit schema with correct app name and team, deploy workflow references `Yubico/infra-deploykit` correctly, and no unnecessary infrastructure is declared

## Definition of Done

- [x] `greet("Alice")` returns `"Hello, Alice!"` (not `None`)
- [x] All existing tests in `test_greet.py` pass
- [x] `GET /greet/{name}` returns `{"greeting": "Hello, {name}!"}` with HTTP 200
- [x] `GET /health` returns HTTP 200
- [x] `Dockerfile` builds a working container image on `python:3.12-slim`
- [x] `deploykit.yaml` is valid with correct app name, team, subdomain, and health check path
- [x] `.github/workflows/deploy.yaml` uses the exact deploykit reusable workflow
- [x] No unnecessary infrastructure declared (no database, bucket, secrets, or egress)
