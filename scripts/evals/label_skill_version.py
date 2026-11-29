#!/usr/bin/env python3
"""Record which skill version an eval iteration ran, when the skill declares none.

skill-eval stores `skill_version` (in iteration_config.json and benchmark.json
metadata) only when the skill's SKILL.md frontmatter has `metadata.version`.
green-code-skill declares no version, so its runs carry none and the report
cannot show which version each iteration evaluated. This script writes the
label afterwards. It changes no result: only the version field is added.

For this demo, iteration 1 of every trial ran the original skill (released as
Green Code 0.1.0) and iteration 2 the improved skill (released as 0.2.0).

Usage: label_skill_version.py ITERATION_DIR VERSION [ITERATION_DIR VERSION ...]
"""
import json
import sys
from pathlib import Path


def _set(path, getter, version):
    data = json.loads(path.read_text())
    target = getter(data)
    existing = target.get("skill_version")
    if existing and existing != version:
        raise ValueError(f"{path} already has skill_version {existing!r}, refusing to replace it with {version!r}")
    target["skill_version"] = version
    path.write_text(json.dumps(data, indent=2) + "\n")


def label(iteration_dir, version):
    iteration_dir = Path(iteration_dir)
    _set(iteration_dir / "benchmark.json", lambda d: d.setdefault("metadata", {}), version)
    _set(iteration_dir / "iteration_config.json", lambda d: d, version)


def main(argv):
    if not argv or len(argv) % 2:
        print(__doc__, file=sys.stderr)
        return 64
    for iteration_dir, version in zip(argv[::2], argv[1::2]):
        label(iteration_dir, version)
        print(f"{iteration_dir}: skill_version {version}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
