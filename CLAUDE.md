# Instructions for AI coding agents

Read `docs/plan.md` (modules M0–M18) and `CONTRIBUTING.md` before changing anything.

## Learning mode (important)
The owner builds every 📚 module **by hand to learn it**. For 📚 modules, agents must:
- teach the concept, write or review **tests**, give hints and review code;
- **not** write the implementation unless explicitly asked.
🤖 modules (`ui/`) are vibe-coded: agents may generate them in full.

## Rules
- Layout: `packages/<name>/src/<name>/`, tests in `packages/<name>/tests/`. uv workspace; Python 3.15.
- Run `make check` before claiming anything works.
- Every code change updates that module's `CHANGELOG.md` (CI enforces it).
- Never put secrets, personal contact details or real API keys in code, tests or fixtures.
- LLM calls: default `claude-opus-5-5`, cheap tier `claude-haiku-5-5`; check `stop_reason`
  (including `refusal`) before reading content; never use forced `tool_choice`.
- Unit tests make no network calls; real API tests live under `tests/live/` with `@pytest.mark.live`.
