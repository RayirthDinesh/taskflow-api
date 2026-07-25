# taskflow-api

Tiny in-memory task API (FastAPI), used as a test subject for the
[Self-Healing Autonomous SRE Agent](https://github.com/RayirthDinesh/Self-Healing-Autonomous-DevOps-Agent).
Push to `main` or `bug/*` runs pytest in CI; on failure CI POSTs the logs to
the agent's webhook, which diagnoses, fixes, validates, and opens a PR.

## Layout

```
app/main.py          # POST /tasks, GET /tasks?sort=priority
tests/test_tasks.py  # pytest suite (TestClient), all green on main
requirements.txt     # fastapi, httpx, pytest
.github/workflows/ci.yml
```

## Run locally

```bash
pip install -r requirements.txt
pytest -v --tb=long
```

## Planted bug

| Branch                   | Failure mode                                                        |
|--------------------------|--------------------------------------------------------------------|
| `bug/keyerror-optional-due` | `create_task` does `payload["due"]` on an optional field → `KeyError` → HTTP 500 when `due` is omitted |

Gold fix: `payload.get("due")`.
