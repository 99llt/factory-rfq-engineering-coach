#!/usr/bin/env python3
"""Manage local coaching checkpoints for factory-rfq-engineering-coach."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


SCHEMA_VERSION = 1
MODULES = ("decomposition", "evidence", "evaluation", "operations", "ownership")
STATUSES = ("not-started", "in-progress", "complete")
LEARNER_PATTERN = re.compile(r"^[A-Za-z0-9_-]{1,64}$")


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def validate_learner_id(value: str) -> str:
    if not LEARNER_PATTERN.fullmatch(value):
        raise ValueError("learner id must contain 1-64 letters, digits, hyphens, or underscores")
    return value


def resolve_state_path(explicit: str | None, learner_id: str) -> Path:
    if explicit:
        return Path(explicit).expanduser().resolve()
    learner = validate_learner_id(learner_id)
    return Path.home() / ".factory-rfq-engineering-coach" / f"{learner}.json"


def new_state(learner_id: str) -> dict[str, Any]:
    now = utc_now()
    return {
        "schema_version": SCHEMA_VERSION,
        "learner_id": validate_learner_id(learner_id),
        "created_at": now,
        "updated_at": now,
        "current_focus": None,
        "capabilities": {
            module: {"score": None, "evidence": [], "updated_at": None}
            for module in MODULES
        },
        "modules": {},
        "session_log": [],
    }


def load_state(path: Path) -> dict[str, Any]:
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"state file does not exist: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"state file is not valid JSON: {path}: {exc}") from exc

    if not isinstance(state, dict) or state.get("schema_version") != SCHEMA_VERSION:
        raise ValueError(f"unsupported state schema in {path}")
    if state.get("learner_id") is None:
        raise ValueError(f"missing learner_id in {path}")
    validate_learner_id(str(state["learner_id"]))
    return state


def atomic_write(path: Path, state: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(state, ensure_ascii=False, indent=2) + "\n"
    handle, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp_name, path)
    except Exception:
        try:
            os.unlink(temp_name)
        except FileNotFoundError:
            pass
        raise


def command_init(args: argparse.Namespace) -> int:
    path = resolve_state_path(args.state, args.learner)
    if path.exists() and not args.force:
        raise ValueError(f"state file already exists: {path}; pass --force to replace it")
    state = new_state(args.learner)
    atomic_write(path, state)
    print(path)
    return 0


def command_show(args: argparse.Namespace) -> int:
    path = resolve_state_path(args.state, args.learner)
    state = load_state(path)
    print(json.dumps(state, ensure_ascii=False, indent=2))
    return 0


def command_record(args: argparse.Namespace) -> int:
    path = resolve_state_path(args.state, args.learner)
    if path.exists():
        state = load_state(path)
    else:
        state = new_state(args.learner)

    now = utc_now()
    capability = state["capabilities"][args.module]
    if args.score is not None:
        capability["score"] = args.score
    capability["updated_at"] = now
    capability.setdefault("evidence", []).append(args.note)
    capability["evidence"] = capability["evidence"][-20:]

    state["current_focus"] = args.module
    state.setdefault("modules", {})[args.module] = {"status": args.status, "updated_at": now}
    state.setdefault("session_log", []).append(
        {
            "at": now,
            "module": args.module,
            "status": args.status,
            "score": args.score,
            "note": args.note,
        }
    )
    state["session_log"] = state["session_log"][-100:]
    state["updated_at"] = now
    atomic_write(path, state)
    print(path)
    return 0


def add_common_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--state", help="explicit JSON state path")
    parser.add_argument("--learner", default="me", help="learner id used by the default state path")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init", help="create a new coaching state")
    add_common_arguments(init_parser)
    init_parser.add_argument("--force", action="store_true", help="replace an existing state")
    init_parser.set_defaults(handler=command_init)

    show_parser = subparsers.add_parser("show", help="print a coaching state")
    add_common_arguments(show_parser)
    show_parser.set_defaults(handler=command_show)

    record_parser = subparsers.add_parser("record", help="append a coaching checkpoint")
    add_common_arguments(record_parser)
    record_parser.add_argument("--module", required=True, choices=MODULES)
    record_parser.add_argument("--status", required=True, choices=STATUSES)
    record_parser.add_argument("--score", type=int, choices=range(0, 5))
    record_parser.add_argument("--note", required=True, help="short evidence note")
    record_parser.set_defaults(handler=command_record)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        return args.handler(args)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

