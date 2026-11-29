#!/usr/bin/env python3
"""Find the Copilot CLI session a prompt-mode run created.

`--trust-folder` (needed to load a stage's project skills) cannot be combined
with `--session-id`, so the session id is recovered afterwards: take a snapshot
of $COPILOT_HOME/session-state before the run, then pick the single new session
whose first user message is exactly the prompt we sent.

Usage:
  copilot_session.py snapshot COPILOT_HOME > before.txt
  copilot_session.py find COPILOT_HOME before.txt PROMPT   (prints the session id)
"""
import json
import sys
from pathlib import Path


def snapshot(home):
    state = Path(home) / "session-state"
    return sorted(p.name for p in state.iterdir()) if state.is_dir() else []


def _first_user_message(events_path):
    try:
        for line in events_path.read_text().splitlines():
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if event.get("type") == "user.message":
                return (event.get("data") or {}).get("content")
    except OSError:
        return None
    return None


def find_new_session(home, before, prompt):
    known = set(before)
    matches = [name for name in snapshot(home) if name not in known
               and _first_user_message(Path(home) / "session-state" / name / "events.jsonl") == prompt]
    if len(matches) != 1:
        raise LookupError(f"expected exactly one new session for the prompt, found {len(matches)}")
    return matches[0]


def main(argv):
    if len(argv) >= 2 and argv[0] == "snapshot":
        print("\n".join(snapshot(argv[1])))
        return 0
    if len(argv) == 4 and argv[0] == "find":
        before = Path(argv[2]).read_text().split()
        try:
            print(find_new_session(argv[1], before, argv[3]))
        except LookupError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
        return 0
    print(__doc__, file=sys.stderr)
    return 64


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
