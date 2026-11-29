#!/usr/bin/env python3
"""Was a skill loaded during a GitHub Copilot CLI session? No judge model involved.

Reads the session's events.jsonl and looks for the skill being loaded by name:
a `skill.invoked` session event, or a `skill` tool call. A plain file read of
SKILL.md does not count: that is reading, not the agent choosing the skill.

Usage: trigger_check.py EVENTS_JSONL --skill NAME   (prints true or false)
"""
import argparse
import json
import sys
from pathlib import Path


def _events(path):
    for line in Path(path).read_text().splitlines():
        try:
            yield json.loads(line)
        except json.JSONDecodeError:
            continue


def skill_loaded(events_path, skill):
    for event in _events(events_path):
        data = event.get("data") or {}
        if event.get("type") == "skill.invoked" and data.get("name") == skill:
            return True
        if event.get("type") == "tool.execution_start" and data.get("toolName") == "skill":
            arguments = data.get("arguments") or {}
            if skill in (arguments.get("skill"), arguments.get("name")):
                return True
    return False


def summarize(cases):
    def count(expected):
        group = [c for c in cases if c["should_trigger"] is expected]
        return {"total": len(group), "triggered": sum(1 for c in group if c["triggered"])}
    return {"shouldTrigger": count(True), "shouldNotTrigger": count(False)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("events")
    parser.add_argument("--skill", required=True)
    args = parser.parse_args(argv)
    print("true" if skill_loaded(args.events, args.skill) else "false")
    return 0


if __name__ == "__main__":
    sys.exit(main())
