# Local coaching state

Use state only for continuity. Do not store customer documents, drawing contents, credentials, source code, resumes, or personal profiles.

## Default location

`~/.factory-rfq-engineering-coach/{learner_id}.json`

Use `me` when the learner does not provide an identifier.

## Commands

Initialize a state file:

```bash
python scripts/state_tool.py init --learner me
```

Show the current state:

```bash
python scripts/state_tool.py show --learner me
```

Record a checkpoint:

```bash
python scripts/state_tool.py record --learner me --module evidence --status in-progress --score 3 --note "Preserved message text and drawing coordinates; conflict transition still missing"
```

Pass `--state <path>` to use an explicit file. An explicit path takes precedence over `--learner`.

## Schema

```json
{
  "schema_version": 1,
  "learner_id": "me",
  "created_at": "2026-08-10T00:00:00Z",
  "updated_at": "2026-08-10T00:00:00Z",
  "current_focus": "evidence",
  "capabilities": {
    "decomposition": {"score": null, "evidence": [], "updated_at": null},
    "evidence": {"score": 3, "evidence": ["short checkpoint note"], "updated_at": "..."},
    "evaluation": {"score": null, "evidence": [], "updated_at": null},
    "operations": {"score": null, "evidence": [], "updated_at": null},
    "ownership": {"score": null, "evidence": [], "updated_at": null}
  },
  "modules": {
    "evidence": {"status": "in-progress", "updated_at": "..."}
  },
  "session_log": [
    {"at": "...", "module": "evidence", "status": "in-progress", "score": 3, "note": "..."}
  ]
}
```

## Integrity rules

- Accept only the five module IDs in `learning-map.md`.
- Accept status `not-started`, `in-progress`, or `complete`.
- Accept integer scores from 0 through 4, or omit the score.
- Append evidence and session log entries; do not erase earlier checkpoints.
- Write atomically so interruption cannot leave partial JSON.
- Keep only the latest 100 session log entries and 20 evidence notes per capability.

