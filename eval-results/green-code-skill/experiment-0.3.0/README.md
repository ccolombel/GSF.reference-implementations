# Experiment: a clearer description (0.3.0, not shipped)

**The change is one line:** the `description` in `tools/gsf/green-code-skill/SKILL.md`, in [this commit](https://github.com/ccolombel/GSF.reference-implementations/commit/dd5cbd194b9a33619dc91e5760740f052d93d7ba). Everything else on this branch is evidence: [compared with the demo branch](https://github.com/ccolombel/GSF.reference-implementations/compare/demo/roundtable-2026-12...experiment/description-v0.3.0), it adds that commit and one commit of results.

**Why:** the harder triggering set found that the original description misses design questions about agents and LLM applications: the skill was picked 15 times out of 18 when it should have been, and 0 out of 18 when it should not. The new description covers design questions and LLM/agent work, and states the exclusions where the agent chooses skills.

**Before** (v0.1.0 and v0.2.0):

> Apply Green Software Foundation patterns and SCI (Software Carbon Intensity) principles when generating new code or reviewing existing code. Use this skill whenever the user asks to write, refactor, optimize, or review code with any mention of sustainability, carbon footprint, energy efficiency, green coding, eco-friendly software, climate impact, or compute/cloud cost reduction — and proactively when designing cloud architectures, AI/ML pipelines, agentic AI systems, web frontends, or data-handling code where green patterns measurably reduce emissions. Covers 40+ patterns across Development, Architecture, AI/ML, and agentic AI workloads (retry budgets, planning depth, model right-sizing, response caching, loop-safe tool calling).

**After** (0.3.0):

> Apply Green Software Foundation patterns and SCI (Software Carbon Intensity) principles to code and to design decisions. Use this skill when the user writes, reviews, refactors or optimizes code, or asks a design or architecture question, about cloud services, data pipelines, AI/ML training or inference, LLM applications and agents (tool calling, retries, response caching, model choice), or web frontends, and whenever energy, carbon, sustainability or compute/cloud cost comes up, even without green wording. Do not use it for unit-test scaffolding, one-line bug fixes, pure renames or syntax questions, or intentional load or stress tests. Covers 40+ patterns across Development, Architecture, AI/ML and agentic AI workloads.

## Results

| | Original description (v0.1.0, v0.2.0) | This description (0.3.0) |
|---|---|---|
| Picked when it should be (harder set) | 15 of 18 | 18 of 18 |
| Picked when it should not be (harder set) | 0 of 18 | 2 of 18 (both on a plain React UI task) |
| Share of checks met (3 trials, quality suite) | 95% (v0.2.0) | 90% |
| Blind comparison vs v0.2.0 | | 12 wins, 11 losses, 1 tie |

The quality runs for 0.3.0 happened two days after those for v0.2.0, so the lower share may be partly drift in the LLM judge (the blind comparison, which judges both answers together, is a draw). It was not shipped because it also engages on plain frontend work. Whether the skill should do that is a scope decision for GSF.

This experiment cost 55.38 credits: 12.85 for the harder triggering run and 42.53 for the three quality trials (rows marked "experiment 0.3.0" in `eval-results/green-code-skill/costs.json`).

Files: `triggers-hard-v0.3.0.json` and `trials/trial-N/iteration-3/` (labelled `0.3.0-experiment`).
