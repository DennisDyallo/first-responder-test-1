# Design Overview

## 1. Overview

This project fixes a bug in the `greet()` function: it currently calls `print()` internally but should instead **return** the greeting string to the caller. The `__main__` block already calls `print(greet("World"))`, so the fix aligns implementation with the docstring and caller expectations.

The app is deployed to Yubico's infra-deploykit platform and must expose a `GET /health` endpoint returning HTTP 200.

---

## 2. Architecture

```
┌──────────────────────────────────┐
│           greet.py               │
│                                  │
│  greet(name) → str               │
│    returns "Hello, {name}!"      │
│                                  │
│  __main__:                       │
│    print(greet("World"))         │
└──────────────────────────────────┘

┌──────────────────────────────────┐
│           app server             │
│  GET /health → 200 OK            │
│  (required by deploykit)         │
└──────────────────────────────────┘
```

Single-component Python application. No database, no object storage, no external egress.

---

## 3. Key Components

| Component | File | Responsibility |
|-----------|------|----------------|
| `greet` function | `greet.py` | Returns a formatted greeting string for a given name |
| Entry point | `greet.py` (`__main__`) | Prints the greeting when run directly |
| Health endpoint | app server | Responds `200 OK` to `GET /health` for deploykit liveness checks |
| Tests | `test_greet.py` | pytest suite verifying `greet()` returns the correct string |

---

## 4. Data Flow

```
Caller
  │
  ▼
greet(name: str)
  │
  ▼
returns "Hello, {name}!"   ← fix: return instead of print
  │
  ▼
Caller decides what to do with the string
(e.g. __main__ prints it, tests assert on it)
```

**Before fix:** `greet()` calls `print()` internally and returns `None`.
**After fix:** `greet()` returns the string; `__main__` prints the return value.

---

## 5. Technology Choices

| Technology | Rationale |
|-----------|-----------|
| **Python** | Existing codebase language |
| **pytest** | Standard Python test runner; specified in interview answers |
| **deploykit (Yubico)** | Target deployment platform; `deploykit.yaml` already configured |
| **No framework** | App logic is a pure function; only a minimal HTTP server is needed for the `/health` endpoint |

### deploykit configuration (no changes required)

The existing `deploykit.yaml` is correct as-is:
- No external egress (`egressFQDNs: []`)
- No database or object storage needed
- Single component on port 8080 with `/health` check
- `name`, `team`, and `subdomain` unchanged
