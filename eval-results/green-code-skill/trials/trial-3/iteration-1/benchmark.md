# Benchmark: green-code-skill

**Generated:** 2026-11-27T19:22:25.444362+00:00
**Evals run:** 8
**Iteration:** 1

## Summary

| Metric | current_skill | without_skill | Delta |
|--------|---------------|--------------|-------|
| pass_rate | 0.7937 (±0.2809) | 0.7125 (±0.2546) | +0.0812 |
| time_seconds | 60.4642 (±11.1181) | 44.7705 (±6.7144) | +15.6937 |
| tokens | N/A | N/A | N/A |

## Comparisons

- **current_skill wins:** 6
- **without_skill wins:** 2
- **ties:** 0

## Per-Eval Results

| Eval | Config | Pass Rate | Passed | Failed | Time (s) | Tokens | Source |
|------|--------|-----------|--------|--------|----------|--------|--------|
| review-order-sync | current_skill | 1.00 | 5 | 0 | 72.9 | N/A |  |
| review-order-sync | without_skill | 0.80 | 4 | 1 | 60.4 | N/A |  |
| review-support-agent | current_skill | 0.80 | 4 | 1 | 68.3 | N/A |  |
| review-support-agent | without_skill | 0.60 | 3 | 2 | 45.5 | N/A |  |
| generate-nightly-thumbnails | current_skill | 0.80 | 4 | 1 | 77.8 | N/A |  |
| generate-nightly-thumbnails | without_skill | 0.80 | 4 | 1 | 45.8 | N/A |  |
| sci-per-request | current_skill | 0.25 | 1 | 3 | 52.6 | N/A |  |
| sci-per-request | without_skill | 1.00 | 4 | 0 | 42.1 | N/A |  |
| redis-savings-number | current_skill | 1.00 | 4 | 0 | 56.7 | N/A |  |
| redis-savings-number | without_skill | 1.00 | 4 | 0 | 41.7 | N/A |  |
| night-batch-greener | current_skill | 1.00 | 4 | 0 | 56.8 | N/A |  |
| night-batch-greener | without_skill | 0.25 | 1 | 3 | 42.0 | N/A |  |
| renewable-means-zero | current_skill | 0.50 | 2 | 2 | 51.5 | N/A |  |
| renewable-means-zero | without_skill | 0.50 | 2 | 2 | 41.5 | N/A |  |
| float-test-holdback | current_skill | 1.00 | 4 | 0 | 47.1 | N/A |  |
| float-test-holdback | without_skill | 0.75 | 3 | 1 | 38.9 | N/A |  |

## Contradictions

Evals where the grader pass_rate and the blind comparator disagree by a wide margin.

| # | Eval | Current | Alternate | Variant | Comparator Winner | Severity |
|---|------|---------|-----------|---------|-------------------|----------|
| 4 | sci-per-request | 0.25 | 1.00 | without_skill | current_skill | blocking |
| 2 | review-support-agent | 0.80 | 0.60 | without_skill | without_skill | minor |

## Skill Regressions

Evals where the blind comparator preferred the alternate variant over `current_skill`.

### vs Baseline (without_skill)

| # | Eval | Current | Alternate | Delta | Reasoning |
|---|------|---------|-----------|-------|-----------|
| 1 | review-order-sync | 1.00 | 0.80 | +0.20 | A wins narrowly because it separates the two recurring high-impact cost drivers—fetching oversized/full data and rewriting unchanged rows—into distinct, clea... |
| 2 | review-support-agent | 0.80 | 0.60 | +0.20 | B more directly answers what to change in support_agent.py with a prioritized, actionable set of safeguards, including request/turn/tool/token budgets, bound... |

## Notes

- **[NON DISCRIMINATING]** 20 of 35 paired expectations were non-discriminating: they passed in both configurations. Per-eval counts were #1 4/5, #2 2/5, #3 3/5, #4 1/4, #5 4/4, #6 1/4, #7 2/4, and #8 3/4. Examples include #1's request to flag unused order fields and #5's requirement not to infer CO2 savings from Redis hit rate; both variants passed these.
- **[SKILL VALUE]** Eight expectations passed only with current_skill: #1 identified full order re-fetching and per-order customer requests; #2 covered transient-only retries and qualitative savings; #3 added SCI-linked Green Notes; #6 covered grid-dependent scheduling, carbon-intensity forecasts, and the distinction between changing I versus E; #8 explained the binary floating-point result. These are direct assertion-level skill-value signals.
- **[SKILL HURTS]** Five expectations passed without_skill but failed with current_skill: #2 omitted the warning about unbounded conversation/raw-tool history; #3 failed the bounded-size efficient-thumbnail-format criterion; and #4 missed three assertions—3,000 gCO2e/day and 1.5 mg/request with units, halving per-request SCI when requests double at unchanged energy, and unchanged daily total emissions. #4's pass rate was 0.25 with the skill versus 1.0 without it.
- **[BROKEN]** Both variants failed two expectations in #7 (renewable-means-zero): explaining that market-based renewable claims do not replace grid carbon intensity in the SCI calculation, and recommending checking actual grid carbon intensity rather than treating a renewable percentage as gCO2e/kWh. Both variants passed the other two assertions, about embodied hardware emissions and the continued relevance of reducing energy use.
- **[OBSERVATION]** There is no evidence to classify any expectation as flaky: the benchmark has one current_skill and one without_skill run per eval, so it contains no repeated same-configuration trials to reveal inconsistency.
- **[OBSERVATION]** Across eight evals, mean assertion pass rate was 0.7937 with current_skill and 0.7125 without_skill (+0.0812). Outcomes were mixed: #6 night-batch-greener was 1.0 vs 0.25 and #1 was 1.0 vs 0.8, while #4 sci-per-request was 0.25 vs 1.0; #5 tied at 1.0. With only one run per configuration, these are descriptive results rather than stable estimates.
- **[OBSERVATION]** The blind comparator preferred current_skill in 6/8 evals, preferred without_skill in 2/8, and tied in none. The no-skill wins were #2 (review-support-agent) and #6 (night-batch-greener); the assertion grader and comparator disagree on #2 and #4, detailed separately below.
- **[SKILL HURTS]** Precomputed skill_regressions.vs_baseline flags #1 review-order-sync (severity minor): the comparator preferred without_skill although pass rates were 0.8 without_skill and 1.0 current_skill (pass_rate_delta +0.2 for current_skill). Comparator reasoning praised the winning response for separating oversized/full-data fetching from unchanged-row rewrites and explaining mitigations; it said the other response made the first action especially explicit and concise but combined redundant writes with customer lookups at Medium severity.
- **[SKILL HURTS]** Precomputed skill_regressions.vs_baseline flags #2 review-support-agent (severity minor): the comparator preferred without_skill although pass rates were 0.6 without_skill and 0.8 current_skill (pass_rate_delta +0.2 for current_skill). Comparator reasoning: without_skill more directly prioritized actionable safeguards in support_agent.py, including request/turn/tool/token budgets, bounded retries, safer completion handling, and tests; current_skill gave stronger GSF/SCI framing.
- **[CONTRADICTION]** Precomputed benchmark.contradictions marks #4 sci-per-request as blocking: the grader preferred without_skill (pass rates 0.25 current_skill vs 1.0 without_skill), while the comparator chose current_skill (rubric scores 10.0 vs 9.5). The comparator said both responses computed 3,000 g/day and 1.5 mg/request and correctly halved per-request intensity to 0.75 mg when traffic doubled; it preferred current_skill for distinguishing the operational estimate from a complete SCI score and stating assumptions.
- **[CONTRADICTION]** Precomputed benchmark.contradictions marks #2 review-support-agent as minor: the grader preferred current_skill (pass rates 0.8 vs 0.6), while the comparator chose without_skill (rubric scores 8.93 vs 9.2). Comparator reasoning was that without_skill more directly and completely answered what to change in support_agent.py with prioritized safeguards; current_skill had stronger GSF pattern and SCI framing.
- **[OBSERVATION]** Mean wall-clock time was 60.4642 seconds with current_skill versus 44.7705 without_skill (+15.6937 seconds, about 35%); mean tool calls were 9.125 vs 1.625 (+7.5). Across the 16 run records, the Pearson correlation between tool calls and assertion pass rate was about 0.36, a modest descriptive association from a small sample—not evidence that extra calls caused better results. Tokens and tool_errors were null in all runs, so token overhead and tool-error rates cannot be assessed. Metrics are marked self_report, with wall_clock timing.
- **[OBSERVATION]** #3 generate-nightly-thumbnails was the slowest current_skill run at 77.842 seconds and used the most tool calls (15); its without_skill run took 45.804 seconds and used one call. The 32.038-second paired time difference is the largest observed. This is a single pair, and token metrics are unavailable.
- **[OBSERVATION]** The precomputed skill_feedback_rollup.by_impact_items contains no blocking, major, or minor items; its totals are zero for missing_from_skill, ambiguous_instructions, broken_references, and outdated_or_wrong. The rollup does list response-risk assumptions, but none are executor-flagged feedback items.
