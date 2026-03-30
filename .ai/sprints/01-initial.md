# Sprint 01 — Fix greet() and make deployable

## Sprint Goal

Fix the `greet()` function to return instead of print, wrap it in a Flask HTTP service with health check, and package everything for deploykit deployment.

## Tasks

- [x] Fix greet bug and build Flask HTTP service with tests
  - [x] python-coder: Fix `greet()` in `greet.py` to return instead of print. Create `app.py` with Flask app exposing `GET /greet?name=X` (calls `greet()`, defaults to "World") and `GET /health` (returns 200 with `{"status": "ok"}`). Bind to port 8080. Create `requirements.txt` with `flask` and `gunicorn`. Write pytest tests covering: greet returns correct string, /greet endpoint returns greeting, /greet defaults to "World", /health returns 200. Existing `test_greet.py` already covers the pure function — add `test_app.py` for HTTP layer.
  - [x] _reviewer: Run `pytest` and verify all tests pass. Verify `greet()` returns a string (not None). Verify `/health` returns 200. Verify `/greet?name=Alice` returns "Hello, Alice!".

- [x] Create Dockerfile and README for deployment
  - [x] python-coder: Create `Dockerfile` using `python:3.12-slim` base — install dependencies from `requirements.txt`, copy app files, run gunicorn binding to `0.0.0.0:8080`. Ensure read-only filesystem compatibility (no disk writes outside `/tmp`). Create `README.md` documenting: what the app does, how to run locally (`pip install -r requirements.txt`, `python app.py`), API endpoints (`GET /health`, `GET /greet?name=X`), and deployment info (deploykit via `deploykit.yaml`, auto-deploys on push to main). Review `deploykit.yaml` — confirm no changes needed (no egress, no DB, no secrets).
  - [x] _reviewer: Validate `docker build` succeeds. Verify `deploykit.yaml` is unchanged and correct. Verify README covers endpoints, local dev, and deployment. Verify Dockerfile uses port 8080 and gunicorn.

## Definition of Done

- [x] `greet("Alice")` returns `"Hello, Alice!"` (not prints)
- [x] `pytest` passes all tests (unit + HTTP) with zero failures
- [x] Flask app serves `GET /health` → 200 and `GET /greet?name=X` → greeting string on port 8080
- [x] `Dockerfile` builds successfully with `python:3.12-slim` and runs gunicorn
- [x] `deploykit.yaml` is unchanged (no new egress, DB, or secrets needed)
- [x] `.github/workflows/deploy.yaml` is unchanged
- [x] `README.md` exists with endpoints, local dev, and deployment docs
- [x] App is read-only filesystem compatible (no writes outside `/tmp`)
