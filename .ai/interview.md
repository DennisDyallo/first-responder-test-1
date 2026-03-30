# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Web Framework Choice

The app currently has no HTTP server — it's just a plain Python function. To be deployable with a `/health` endpoint on port 8080, we need a web framework. Which Python web framework should be used to wrap the greet function as an HTTP service?

- [ ] Flask
- [x] FastAPI
- [ ] aiohttp
- [ ] http.server (stdlib only)
- [ ] No preference

> Notes:

---

### Q2: HTTP API Design

How should the `greet` function be exposed as an HTTP endpoint? Should the name parameter come from the URL path, a query parameter, or a JSON body?

- [x] GET /greet/{name} (path param)
- [ ] GET /greet?name=X (query param)
- [ ] POST /greet with JSON body
- [ ] No preference

> Notes:

---

### Q3: Infrastructure Requirements

The deploykit schema supports optional database, bucket, and secrets. This app appears to be a stateless greeting service with no external dependencies. Can we confirm that no infrastructure (database, bucket, secrets) or external egress is needed — keeping the `deploykit.yaml` minimal?

- [x] No infrastructure needed
- [ ] Needs database
- [ ] Needs bucket
- [ ] Needs secrets
- [ ] No preference

> Notes: Keep it simple. No infrastructure needed.

---

### Q4: Dockerfile Base Image

No Dockerfile exists yet. Should we use a slim Python base image (e.g., `python:3.12-slim`), or is there a preferred Yubico base image? Also, should we pin to a specific Python version?

- [x] python:3.12-slim
- [ ] python:3.11-slim
- [ ] Team-preferred base image
- [ ] No preference

> Notes:

---

### Q5: Test Runner in CI

The repo has pytest-style tests in `test_greet.py`. Should the Dockerfile or deployment pipeline include a test step (e.g., `RUN pytest` during build), or is testing handled separately outside the deploy workflow?

- [ ] Include tests in Docker build
- [x] Tests run separately in CI
- [ ] No CI tests needed
- [ ] No preference

> Notes:

---

- [x] All questions answered (check when complete)
