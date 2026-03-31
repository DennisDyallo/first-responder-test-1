# Sprint 1: Fix greet() and add health endpoint

## Sprint Goal

Fix the `greet()` function to return a string instead of printing it, add a `/health` endpoint for deploykit, and document the app.

## Tasks

- [x] Fix greet function and add tests
  - [x] coder: Change `greet()` to return the greeting string instead of printing it, and write pytest tests verifying the return value
  - [x] _reviewer: Confirm `greet()` returns `"Hello, {name}!"`, `__main__` still works, and all tests pass

- [x] Add health endpoint and app server
  - [x] coder: Implement a minimal HTTP server exposing `GET /health` returning 200 OK on port 8080, with tests
  - [x] _reviewer: Verify `GET /health` returns 200 and the server starts cleanly

- [x] 🔄Write README
  - [x] coder: Update `README.md` — ensure "Run locally" section includes `python greet.py` and `python server.py` commands, and "Run tests" section includes `pytest` command; keep existing description and deployment table unchanged
  - [x] _reviewer: Confirm README has runnable commands in "Run locally" (`python greet.py`, `python server.py`) and "Run tests" (`pytest`) sections, and all other sections are accurate

## Definition of Done

- `greet(name)` returns `"Hello, {name}!"` as a string (no internal print)
- `python greet.py` prints `Hello, World!` via `__main__`
- `GET /health` returns HTTP 200 on port 8080
- All pytest tests pass with no failures
- `README.md` documents app purpose, local setup, endpoints, and deployment
- No changes to `deploykit.yaml` or `.github/workflows/deploy.yaml` required
