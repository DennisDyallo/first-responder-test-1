# first-responder-test-1

A minimal Python application with a `greet()` function and an HTTP health endpoint for deploykit.

## What it does

- `greet(name)` — returns the string `"Hello, {name}!"` (pure function, no side effects)
- `GET /health` — returns HTTP 200, required by the deploykit platform for liveness checks

## Run locally

**Greet function:**

```bash
python greet.py
```

**HTTP server:**

```bash
python server.py
```

## Run tests

```bash
pytest
```

Tests cover:
- `greet()` returns the correct string
- `GET /health` returns 200
- Unknown paths return 404

No dependencies beyond the Python standard library.

## Deployment

Deployed via [deploykit](https://deploykit.yubico.com) using `deploykit.yaml`:

| Setting | Value |
|---------|-------|
| Name | `first-responder-test-1` |
| Team | `platform-test@yubico.com` |
| Port | `8080` |
| Subdomain | `first-responder-test-1` |
| Health check | `GET /health` |
| External egress | none |

No environment variables, database, or external services required.