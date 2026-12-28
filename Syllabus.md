runbook-triage-agent/
├── .env.example                 # Committed: placeholder keys, model, pricing, timeouts
├── .env                         # Gitignored: real API key + spending-capped account
├── .gitignore                   # Blocks .env, .venv/, logs/, *.db, caches
├── .dockerignore                # Blocks .env, .venv/, .git/, logs/, frontend/node_modules
├── .python-version              # Pinned to 3.11
├── pyproject.toml               # Dependencies + strict Ruff + pytest settings
├── uv.lock                      # Locked deterministic dependency versions
├── Dockerfile                   # Slim Python image using uv sync --frozen
├── docker-compose.yml           # Backend service + persistent SQLite volume
├── README.md                    # Architecture, trade-offs, eval scorecard, run commands
├── SYLLABUS.md                  # This document
├── NOTES.md                     # Daily 3-line Built / Broke / Learned log
├── main.py                      # Week 1 CLI entry point
├── data/
│   ├── runbooks/                # 6 realistic markdown runbooks
│   └── incidents/sample_logs.json
├── evals/
│   ├── dataset.json             # 20 golden cases (12 normal, 4 refuse, 4 injection)
│   └── run_eval.py              # Reproducible scorer + variant comparison
├── logs/                        # Gitignored: JSONL token/cost logs + local SQLite DB
├── src/runbook_triage/
│   ├── __init__.py
│   ├── config.py                # Validated env config (pydantic-settings)
│   ├── cost.py                  # Token → USD calculator
│   ├── loader.py                # Safe .md path + size loader
│   ├── retry.py                 # Async httpx retries + backoff + Retry-After
│   ├── schemas.py               # Strict Pydantic v2 contracts
│   ├── llm_client.py            # Raw async HTTP + streaming client
│   ├── tools.py                 # 3–4 read-only tools + safe dispatcher
│   ├── agent_loop.py            # Raw ~100-line while loop + step/cost fuses
│   ├── agent_fw.py              # Week 3 framework port (Pydantic AI OR LangGraph)
│   ├── db.py                    # Raw SQLite SQL (sessions, messages, tool_runs)
│   ├── mcp_server.py            # Streamable HTTP MCP tool server
│   └── api.py                   # FastAPI REST + SSE streaming endpoints
├── tests/
│   ├── __init__.py
│   ├── test_loader.py
│   ├── test_retry.py
│   ├── test_schemas.py
│   ├── test_tools.py
│   ├── test_agent_loop.py
│   ├── test_db.py
│   └── test_api.py
└── frontend/                    # Minimal Vite + React + TS accessible SSE UI