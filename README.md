# Greeting Service

A minimal HTTP greeting service built with Flask.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/health` | Health check — returns `{"status": "ok"}` |
| `GET` | `/greet?name=X` | Returns `Hello, X!` (defaults to `World`) |

## Local Development

```bash
pip install -r requirements.txt
python app.py
```

## Running Tests

```bash
pip install pytest
pytest
```

## Deployment

Deployed via [infra-deploykit](https://github.com/nicely/infra-deploykit) on GKE. Push to `main` triggers `.github/workflows/deploy.yaml`.

The `deploykit.yaml` configures the service on port 8080 with a `/health` check endpoint.
