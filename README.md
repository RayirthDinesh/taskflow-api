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

| Branch                   | Difficulty | Failure mode                                                        |
|--------------------------|------------|--------------------------------------------------------------------|
| `bug/keyerror-optional-due` | Easy (1/3) | `create_task` does `payload["due"]` on an optional field → `KeyError` → HTTP 500 when `due` is omitted |

Gold fix: `payload.get("due")`.

**Source:** hand-authored for the SRE agent's test suite — not taken from a public
bug dataset. It reproduces a classic real-world archetype: an **unguarded dict
access on an optional request field** (one of the most common HTTP 500 causes in
Python web handlers). Approach inspired by fault-injection benchmarks such as
[BugsInPy](https://github.com/soarsmu/BugsInPy), but kept on modern deps (py3.11,
clean `requirements.txt`) so the agent's Docker validator reproduces it reliably.
Ranked **easiest** of the three: a crash with a direct traceback naming the key.
