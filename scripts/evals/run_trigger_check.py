#!/usr/bin/env python3
"""Triggering check: is green-code-skill picked when it should be, and only then?

Each prompt runs in its own fresh Copilot CLI session, with the skill installed
as a discoverable project skill but never mentioned. The session events show
whether the agent loaded it. There is no judge model.

Prompt sets:
  standard  evals.json cases + triggers.json (clear-cut prompts)
  hard      triggers-hard.json: implicit "should" prompts and borderline
            "should not" prompts taken from the skill's own exclusions

Usage:
  run_trigger_check.py --label v0.1.0 [--set standard|hard] [--trials N]
                       [--skill-dir DIR] [--competitor DIR ...]
                       [--excluded-tools TOOL ...] [--dry-run]

--skill-dir picks the version of the skill to test (default: this checkout).
--competitor installs another skill next to it, to simulate several skills
competing for the same prompt.
Environment: RUNS, MODEL, EFFORT, COPILOT_HOME as in run-skill-eval.sh.
Writes eval-results/green-code-skill/triggers[-hard]-<label>.json (counts and
per-case booleans only; no prompts or answers).
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import copilot_session
import trigger_check

SKILL = "green-code-skill"
REPO = Path(__file__).resolve().parents[2]
EVALS_DIR = REPO / "evals" / "skills" / SKILL


def _prompts(prompt_set):
    if prompt_set == "hard":
        for t in json.loads((EVALS_DIR / "triggers-hard.json").read_text()):
            yield {"source": "triggers-hard", "id": t["id"], "prompt": t["query"], "should_trigger": t["should_trigger"]}
        return
    for e in json.loads((EVALS_DIR / "evals.json").read_text())["evals"]:
        yield {"source": "evals", "id": e["id"], "prompt": e["prompt"], "should_trigger": e["should_trigger"]}
    for t in json.loads((EVALS_DIR / "triggers.json").read_text()):
        yield {"source": "triggers", "id": None, "prompt": t["query"], "should_trigger": t["should_trigger"]}


def build_cases(prompt_set, trials):
    return [dict(case, trial=trial) for trial in range(1, trials + 1) for case in _prompts(prompt_set)]


def skill_name(skill_dir):
    match = re.search(r"^name:\s*['\"]?([^'\"\n]+)", (Path(skill_dir) / "SKILL.md").read_text(), re.M)
    if not match:
        raise ValueError(f"no name in {skill_dir}/SKILL.md")
    return match.group(1).strip()


def expected_project_skills(skill, competitor_names):
    return sorted([skill, *competitor_names])


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--label", required=True)
    parser.add_argument("--set", dest="prompt_set", choices=["standard", "hard"], default="standard")
    parser.add_argument("--trials", type=int, default=1)
    parser.add_argument("--skill-dir", default=str(REPO / "tools" / "gsf" / SKILL))
    parser.add_argument("--competitor", action="append", default=[])
    parser.add_argument("--excluded-tools", nargs="*", default=[])
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    runs = Path(os.environ.get("RUNS", "/Users/Shared/gsf-evals"))
    model = os.environ.get("MODEL", "gpt-6-luna")
    effort = os.environ.get("EFFORT", "medium")
    home = Path(os.environ.get("COPILOT_HOME", runs / "copilot-home"))
    if not (home / "settings.json").is_file():
        sys.exit(f"error: no isolated Copilot home at {home}")
    env = {**os.environ, "COPILOT_HOME": str(home)}
    version = re.search(r"\d+(\.\d+)+", subprocess.run(["copilot", "--version"], capture_output=True, text=True).stdout)
    skill_dir = Path(args.skill_dir)
    revision = subprocess.run(["git", "-C", str(skill_dir), "log", "-1", "--format=%H", "--", "."],
                              capture_output=True, text=True, check=True).stdout.strip()
    competitors = [Path(c) for c in args.competitor]
    competitor_names = [skill_name(c) for c in competitors]
    expected = expected_project_skills(SKILL, competitor_names)
    root = runs / f"trigger-{args.prompt_set}-{args.label}-{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}"

    results = []
    for n, case in enumerate(build_cases(args.prompt_set, args.trials), start=1):
        stage = root / f"case-{n}"
        shutil.copytree(skill_dir, stage / ".github" / "skills" / SKILL)
        for comp, name in zip(competitors, competitor_names):
            shutil.copytree(comp, stage / ".github" / "skills" / name)
        shutil.copytree(EVALS_DIR / "files", stage / "files")
        listing = json.loads(subprocess.run(["copilot", "skill", "list", "--json"], cwd=stage, env=env,
                                            capture_output=True, text=True, check=True).stdout)
        project = sorted(s["name"] for s in listing if s.get("source") != "builtin")
        if project != expected:
            sys.exit(f"error: case {n}: expected project skills {expected}, got {project}")
        command = ["copilot", "-p", case["prompt"], "--trust-folder", "--no-auto-update", "--model", model,
                   "--reasoning-effort", effort, "--allow-tool=read, write",
                   "--log-dir", str(stage / "copilot-logs"), "--no-ask-user"]
        if args.excluded_tools:
            command += ["--excluded-tools", *args.excluded_tools]
        if args.dry_run:
            print(f"case {n} ({case['source']} {case['id']} trial {case['trial']}, should_trigger={case['should_trigger']})")
            continue
        before = copilot_session.snapshot(home)
        try:
            subprocess.run(["timeout", "600", *command], cwd=stage, env=env, stdin=subprocess.DEVNULL,
                           stdout=(stage / "copilot.log").open("w"), stderr=subprocess.STDOUT, check=True)
        except subprocess.CalledProcessError as exc:
            sys.exit(f"error: case {n}: copilot exited with {exc.returncode}; stage kept at {stage}; nothing written")
        session = copilot_session.find_new_session(home, before, case["prompt"])
        triggered = trigger_check.skill_loaded(home / "session-state" / session / "events.jsonl", SKILL)
        results.append({"source": case["source"], "id": case["id"], "trial": case["trial"],
                        "should_trigger": case["should_trigger"], "triggered": triggered})
        print(f"case {n}: {case['id']} trial {case['trial']} should_trigger={case['should_trigger']} triggered={triggered}")

    if args.dry_run:
        print(f"copilot {version.group(0) if version else '?'}, model {model}, effort {effort}, "
              f"skill revision {revision}, competitors {competitor_names}, excluded tools {args.excluded_tools}")
        shutil.rmtree(root)
        return 0
    out = {"label": args.label, "set": args.prompt_set, "trials": args.trials, "skillRevision": revision,
           "competitors": competitor_names, "excludedTools": args.excluded_tools, "model": model, "effort": effort,
           "copilotVersion": version.group(0) if version else None, **trigger_check.summarize(results),
           "cases": results}
    suffix = "" if args.prompt_set == "standard" else f"-{args.prompt_set}"
    target = REPO / "eval-results" / SKILL / f"triggers{suffix}-{args.label}.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(out, indent=2) + "\n")
    print(f"wrote {target}: should {out['shouldTrigger']}, should not {out['shouldNotTrigger']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
