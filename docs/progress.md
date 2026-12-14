# Progress log

## 2026-12-14

**Built**
- Project skeleton created: uv workspace (`pitwiz_core`, `pitwiz_api`), Vite web app, dev Postgres, CI, pre-commit.

**Concepts**
- `uv sync` makes `.venv` match `uv.lock`; it doesn't upgrade just because newer releases exist.
- `data/` is ignored because it is large and can be fetched again.
- A uv workspace shares one environment, so `core` could import FastAPI by mistake without any error.

**Open questions**
- `docs/plan.md` still needs the exported plan.
- How to enforce "core never imports FastAPI" automatically.

**Next step**
- Choose between: design `model.py`, explore one FastF1 session, or write the first adapter test.
