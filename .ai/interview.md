# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Web Framework

The app needs a `GET /health` endpoint returning HTTP 200. What web framework should serve it?

- [x] Flask
- [ ] FastAPI
- [ ] http.server (stdlib)
- [ ] aiohttp
- [ ] No preference

> Notes:

---

### Q2: Greeting Endpoint

Should the `greet()` function be exposed as an HTTP endpoint (e.g., `GET /greet?name=World`), or is it only used internally/by tests?

- [x] Expose as HTTP endpoint
- [ ] Internal use only
- [ ] Both
- [ ] No preference

> Notes:

---

### Q3: Greeting Signature

Does `greet()` currently take a `name` parameter, or is the greeting hardcoded? Should it accept a name argument after the fix?

- [x] Keep current signature
- [ ] Add name parameter if missing
- [ ] No preference

> Notes:

---

### Q4: Test Coverage

Should the fix include unit tests verifying `greet()` returns (not prints) the expected string?

- [x] Yes with pytest
- [ ] Yes with unittest
- [ ] No tests needed
- [ ] No preference

> Notes:

---

### Q5: Dockerfile

Does a `Dockerfile` already exist, or should one be created? If created, should it use a minimal Python base image?

- [ ] Already exists
- [x] Create with python:3.12-slim
- [ ] Create with python:3.12-alpine
- [ ] No preference

> Notes:

---

- [x] All questions answered (check when complete)
