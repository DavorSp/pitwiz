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

### Exploring FastF1 (2021 French GP, qualifying)

**Built**
- `scripts/explore_session.py`: cache, session load, lap table, car and position data of the fastest lap.

**Concepts**
- Car data (374 rows, ~0.24 s) and position data (410 rows, ~0.22 s) have different, slightly irregular timestamps.
- `Date` is wall-clock time, `SessionTime` counts from session start, `Time` from the start of the slice.
- `LapTime` is missing on 100 of 270 laps; int-like columns are floats so they can hold `NaN`.

**Open questions**
- How to relate the two streams without losing their native time bases.
- `session.load()` tries an F1 sign-in; `ingest` must never stop at a prompt.
- Check how missing-`LapTime` laps overlap with pit laps, and what `DeletedReason` contains.
- Replace the deprecated `Cache.enable_cache` with `Cache.configure`, if not done yet.

### Shared model

**Built**
- `model.py`: `EventSession` and `Lap` (finished by Claude on request, after a first draft by hand).

**Concepts**
- `Mapped` declares a column and its type; `mapped_column` configures it.
- A `ForeignKey` column stores the id; `relationship()` gives the object.
- A unique constraint is what stops the same data being ingested twice.

**Decisions**
- SQLAlchemy models; unique session = source, year, event name, session type.
- Durations are float seconds; deleting a session deletes its laps.

**Open questions**
- Two testing events in one year may share a name and collide.
- Should re-ingesting a stored session update it, skip it or fail?
- How one Parquet file holds two streams with different timestamps.

**Next step**
- Adapt the model by hand, then write the Alembic setup or the first adapter test.

### First tests

**Built**
- `db_session` fixture and first model test (written by Claude on request); Postgres service in CI.

**Concepts**
- A fixture sets up and cleans up; each test runs in a transaction that is rolled back.

**Next step**
- Write the duplicate-session test by hand, then the Alembic migration.

## 2026-12-15

**Built**
- Duplicate-session test; Alembic set up in `core/` and the first migration applied.
- Enum values and constraint names in `model.py`; enum drops in `downgrade()` (done by Claude on request).

**Concepts**
- `create_all` only creates missing tables; migrations record each schema change.
- Autogenerate is a draft to review: it missed dropping the Postgres enum types.
- `pytest.raises` makes an expected error the thing being tested.

**Open questions**
- Tests share the dev database; a separate test database is needed once data is stored.
- Nothing in CI checks that the migration matches the model.

**Next step**
- F1 adapter: fill `EventSession` and `Lap` from FastF1.

