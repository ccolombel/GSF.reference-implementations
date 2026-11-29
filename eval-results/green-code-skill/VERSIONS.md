# Skill version labels

`green-code-skill` declares no `metadata.version` in its `SKILL.md`. skill-eval only records a skill version when the skill declares one, so the runs carried none.

After the runs, `scripts/evals/label_skill_version.py` wrote the version each iteration actually evaluated into its `benchmark.json` metadata and `iteration_config.json`. The reports and summaries were then regenerated. No result changed; only the version field was added.

| Iteration (in every trial) | Skill evaluated | Released as |
|---|---|---|
| 1 | original skill (GSF `main` at `03fd604`) | Green Code 0.1.0 |
| 2 | skill with the five eval-driven fixes | Green Code 0.2.0 |

## Triggering checks

- `triggers-v0.1.0.json` and `triggers-v0.2.0.json`: clear-cut prompts, one run each.
- `triggers-hard-v0.1.0.json`: harder prompts, 3 runs each, 4 competing skills, on the original description. v0.1.0 and v0.2.0 have a byte-identical description, so this one measurement covers both releases. Their eval summaries use it.
- A description change was also measured (labelled `0.3.0-experiment`) and not shipped. Its skill change and results are on the branch `experiment/description-v0.3.0`.
