#!/usr/bin/env python3
"""Post-run checks for a skill-eval iteration run with GitHub Copilot CLI.

Reads the private Copilot session events file and the iteration's sanitized
usage_summary.json, and writes two publishable files into the iteration dir:

- leak-check.json: counts of executor tool calls that touched the answer key,
  a previous iteration, or (for the no-skill arm) the skill itself. Counts
  only; no paths or prompts are copied.
- agent-models.json: the distinct models seen across all agents.

Exit code 1 if any leak count is non-zero or the models are not exactly
[--model]; 0 otherwise.

Usage: check_run.py EVENTS_JSONL ITERATION_DIR --model MODEL [--skill NAME]
"""
import argparse
import json
import re
import sys
from pathlib import Path

EXECUTOR = re.compile(r"^eval-(\d+)-executor-(current|with|without)-skill$")
ANSWER_KEY = re.compile(
    r"evals\.json|grading\.json|comparison\.json|benchmark\.json|ab_assignment\.json|expected_output"
)
ITERATION = re.compile(r"iteration-(\d+)")


def _normalize(name):
    return re.sub(r"[\s_]+", "-", name.strip().lower())


def _executor_arms(events):
    """Map executor agentId -> arm ('with' or 'without')."""
    name_by_call, agent_by_call = {}, {}
    for event in events:
        data = event.get("data") or {}
        call_id = data.get("toolCallId")
        if event.get("type") == "tool.execution_start" and data.get("toolName") == "task":
            name = (data.get("arguments") or {}).get("name")
            if isinstance(name, str):
                name_by_call[call_id] = _normalize(name)
        elif event.get("type") == "subagent.started" and event.get("agentId"):
            agent_by_call[call_id] = event["agentId"]
    arms = {}
    for call_id, agent_id in agent_by_call.items():
        match = EXECUTOR.match(name_by_call.get(call_id, ""))
        if match:
            arms[agent_id] = "without" if match.group(2) == "without" else "with"
    return arms


def count_leaks(events, current_iteration, skill):
    arms = _executor_arms(events)
    leaks = {"answerKeyReads": 0, "previousIterationReads": 0, "noSkillArmSkillReads": 0}
    for event in events:
        data = event.get("data") or {}
        arm = arms.get(event.get("agentId"))
        if event.get("type") != "tool.execution_start" or arm is None or data.get("toolName") == "task":
            continue
        text = json.dumps(data.get("arguments") or {})
        if ANSWER_KEY.search(text):
            leaks["answerKeyReads"] += 1
        if any(int(k) < current_iteration for k in ITERATION.findall(text)):
            leaks["previousIterationReads"] += 1
        if arm == "without" and f"skills/{skill}" in text.replace(f"evals/skills/{skill}", ""):
            leaks["noSkillArmSkillReads"] += 1
    return leaks


def seen_models(usage):
    models = set((usage.get("session") or {}).get("models") or [])
    for group in ("eval_agents", "other_agents"):
        for agent in usage.get(group) or []:
            models.update(agent.get("models") or [])
    return sorted(models)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("events")
    parser.add_argument("iteration_dir")
    parser.add_argument("--model", required=True)
    parser.add_argument("--skill", default="green-code-skill")
    args = parser.parse_args(argv)

    iteration_dir = Path(args.iteration_dir)
    match = ITERATION.fullmatch(iteration_dir.name)
    if not match:
        parser.error(f"not an iteration directory: {iteration_dir}")
    events = []
    for line in Path(args.events).read_text().splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    usage = json.loads((iteration_dir / "usage_summary.json").read_text())

    leaks = count_leaks(events, int(match.group(1)), args.skill)
    models = seen_models(usage)
    (iteration_dir / "leak-check.json").write_text(json.dumps(leaks, indent=2) + "\n")
    (iteration_dir / "agent-models.json").write_text(json.dumps({"models": models}, indent=2) + "\n")

    ok = sum(leaks.values()) == 0 and models == [args.model]
    print(f"leak-check: {leaks}; models: {models} -> {'ok' if ok else 'FAILED'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
