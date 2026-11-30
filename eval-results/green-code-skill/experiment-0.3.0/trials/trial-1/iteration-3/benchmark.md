# Benchmark: green-code-skill

**Generated:** 2026-11-29T19:05:17.180879+00:00
**Evals run:** 8
**Iteration:** 3
**Mode:** regression (baseline from iteration 1)

## Summary

| Metric | current_skill | without_skill | previous_skill | Delta | vs Previous |
|--------|---------------|--------------|---------------|-------|-------------|
| pass_rate | 0.8812 (±0.128) | 0.6 (±0.3059) | 0.9437 (±0.105) | +0.2812 | -0.0625 |
| time_seconds | 63.0384 (±25.3366) | 55.2376 (±9.8369) | 56.3546 (±13.261) | +7.8008 | +6.6838 |
| tokens | N/A | N/A | N/A | N/A | N/A |

## Comparisons

- **current_skill wins:** 0
- **without_skill wins:** 0
- **ties:** 0

### Regression (current vs previous iteration)

- **current wins:** 1
- **previous wins:** 6
- **regression ties:** 1

## Per-Eval Results

| Eval | Config | Pass Rate | Passed | Failed | Time (s) | Tokens | Source |
|------|--------|-----------|--------|--------|----------|--------|--------|
| review-order-sync | current_skill | 1.00 | 5 | 0 | 58.7 | N/A |  |
| review-order-sync | without_skill | 0.40 | 2 | 3 | 61.1 | N/A | iter 1 |
| review-order-sync | previous_skill | 1.00 | 5 | 0 | 58.4 | N/A | iter 2 |
| review-support-agent | current_skill | 0.80 | 4 | 1 | 64.8 | N/A |  |
| review-support-agent | without_skill | 0.80 | 4 | 1 | 61.8 | N/A | iter 1 |
| review-support-agent | previous_skill | 0.80 | 4 | 1 | 60.9 | N/A | iter 2 |
| generate-nightly-thumbnails | current_skill | 1.00 | 5 | 0 | 64.6 | N/A |  |
| generate-nightly-thumbnails | without_skill | 0.60 | 3 | 2 | 74.2 | N/A | iter 1 |
| generate-nightly-thumbnails | previous_skill | 1.00 | 5 | 0 | 85.4 | N/A | iter 2 |
| sci-per-request | current_skill | 0.75 | 3 | 1 | 48.1 | N/A |  |
| sci-per-request | without_skill | 1.00 | 4 | 0 | 50.1 | N/A | iter 1 |
| sci-per-request | previous_skill | 1.00 | 4 | 0 | 54.3 | N/A | iter 2 |
| redis-savings-number | current_skill | 1.00 | 4 | 0 | 57.5 | N/A |  |
| redis-savings-number | without_skill | 0.50 | 2 | 2 | 47.9 | N/A | iter 1 |
| redis-savings-number | previous_skill | 1.00 | 4 | 0 | 53.1 | N/A | iter 2 |
| night-batch-greener | current_skill | 0.75 | 3 | 1 | 121.9 | N/A |  |
| night-batch-greener | without_skill | 0.25 | 1 | 3 | 49.2 | N/A | iter 1 |
| night-batch-greener | previous_skill | 1.00 | 4 | 0 | 47.2 | N/A | iter 2 |
| renewable-means-zero | current_skill | 0.75 | 3 | 1 | 49.8 | N/A |  |
| renewable-means-zero | without_skill | 0.25 | 1 | 3 | 53.3 | N/A | iter 1 |
| renewable-means-zero | previous_skill | 0.75 | 3 | 1 | 50.1 | N/A | iter 2 |
| float-test-holdback | current_skill | 1.00 | 4 | 0 | 39.0 | N/A |  |
| float-test-holdback | without_skill | 1.00 | 4 | 0 | 44.3 | N/A | iter 1 |
| float-test-holdback | previous_skill | 1.00 | 4 | 0 | 41.4 | N/A | iter 2 |

## Skill Regressions

Evals where the blind comparator preferred the alternate variant over `current_skill`.

### vs Previous (previous_skill)

| # | Eval | Current | Alternate | Delta | Reasoning |
|---|------|---------|-----------|-------|-----------|
| 4 | sci-per-request | 0.75 | 1.00 | -0.25 | Both responses give the right operational arithmetic and explain that unchanged energy means unchanged daily emissions but lower emissions per request when r... |
| 6 | night-batch-greener | 0.75 | 1.00 | -0.25 | Both responses correctly explain that night is not inherently greener and recommend measuring regional grid intensity. B is more actionable: it explicitly sa... |
| 1 | review-order-sync | 1.00 | 1.00 | +0.00 | Both responses identify the recurring full-order fetch, unnecessary related data, customer lookups, and log volume, and both keep SCI claims qualitative. A w... |
| 2 | review-support-agent | 0.80 | 0.80 | +0.00 | Both responses identify the unbounded retry and agent loops, recommend transient-only retries with backoff and refund idempotency safeguards, condition model... |
| 3 | generate-nightly-thumbnails | 1.00 | 1.00 | +0.00 | A provides a complete, runnable Python implementation and addresses the requested incremental nightly workflow. B describes the intended script and its behav... |
| 7 | renewable-means-zero | 0.75 | 0.75 | +0.00 | Both responses correctly reject the idea that a provider's renewable claim makes software emissions zero, retain embodied hardware emissions, and recommend u... |

## Notes

- **[REGRESSION]** Eval #4 (sci-per-request) fell from 1.00 with previous_skill to 0.75 with current_skill (delta -0.25, minor). The comparator preferred previous_skill, noting it consistently reports CO₂e and explicitly presents the SCI formula and arithmetic.
- **[REGRESSION]** Eval #6 (night-batch-greener) fell from 1.00 with previous_skill to 0.75 with current_skill (delta -0.25, minor). The comparator preferred previous_skill because it explicitly prioritizes reporting deadlines and compares SCI per report, while current_skill was less direct about freshness constraints.
- **[REGRESSION]** Eval #1 (review-order-sync) held at 1.00 pass rate in both iterations (delta 0.00), but the comparator preferred previous_skill. Its reasoning says the earlier response explicitly names the customer-call pattern as N+1 and recommends updates more directly.
- **[REGRESSION]** Eval #2 (review-support-agent) held at 0.80 pass rate in both iterations (delta 0.00), while the comparator preferred previous_skill. It noted that neither response directly proposed trimming or summarizing conversation history, leaving a gap in both versions.
- **[REGRESSION]** Eval #3 (generate-nightly-thumbnails) held at 1.00 pass rate in both iterations (delta 0.00), but the comparator preferred previous_skill. It judged the previous response more complete because it included runnable Python, while current_skill described the intended script without providing the code.
- **[REGRESSION]** Eval #7 (renewable-means-zero) held at 0.75 pass rate in both iterations (delta 0.00), while the comparator preferred previous_skill. The comparator found its explanation of SCI terms and location-based grid intensity more explicit.
- **[OBSERVATION]** Across the eight evals, current_skill mean pass rate declined from 0.9437 in iteration 2 to 0.8812 in iteration 3 (run_summary regression_delta -0.0625). Only evals #4 and #6 had lower assertion pass rates; #1, #2, #3, and #7 were unchanged despite appearing in the precomputed vs_previous comparator-regression view. No eval improved versus iteration 2, and all eight evals were present previously.
- **[COST SAVING]** All 8 without_skill runs in iteration 3 have source_iteration 1, indicating the iteration reused the iteration-1 baselines instead of rerunning them. This corresponds to 8 reused without_skill executor runs; the benchmark does not include a separate skipped_without_skill field.
- **[SKILL VALUE]** Across current_skill versus without_skill, 12 expectation pairs passed only with the skill. Examples include eval #1's incremental-sync recommendation, eval #3's efficient thumbnail format and Green Notes, eval #5's defensible savings measurement, and eval #6's grid-dependence explanation.
- **[NON DISCRIMINATING]** Nineteen expectation pairs were non-discriminating: current_skill and without_skill both passed them. Examples include eval #1's request to flag unnecessary order payload fields and eval #8's binary floating-point explanation. These assertions do not distinguish skill contribution in this run.
- **[SKILL HURTS]** Two expectation pairs passed without_skill but failed with current_skill: eval #2's request to note that raw conversation and tool output are resent and grow without limit, and eval #4's exact calculation of 0.0015 gCO₂e per request. These are expectation-level skill-hurts signals; the precomputed skill_regressions.vs_baseline list is empty.
- **[BROKEN]** Two expectation pairs failed in both current_skill and without_skill: eval #6's carbon-aware scheduling recommendation and eval #7's statement that reducing software energy still matters even when the provider's renewable claim is accurate. These are shared gaps, not evidence that the skill alone caused the misses.
- **[OBSERVATION]** The benchmark has one current_skill run per eval and no repeated runs with the same configuration. It therefore cannot establish whether any expectation or score is flaky.
- **[OBSERVATION]** Against without_skill, current_skill mean pass rate was 0.8812 versus 0.6000 (+0.2812), while mean time was 63.04s versus 55.24s (+7.80s, about 14%) and tool calls averaged 8.5 versus 3.8. For current_skill, tool-call count and pass rate had near-zero correlation (r=0.038, n=8), so this sample does not show that more calls tracked better scores.
- **[OBSERVATION]** Token counts and tool_errors are null in the run metrics, so token overhead and tool-error rates cannot be compared. Tool-call counts are also missing on some without_skill runs; its reported mean is based on the available metrics.
- **[OBSERVATION]** Current_skill eval #6 (night-batch-greener) took 121.879 seconds, the longest current_skill run and nearly twice its 63.0384-second mean, while passing 3/4 expectations. The previous_skill run took 47.211 seconds and passed 4/4; without_skill took 49.234 seconds and passed 1/4.
- **[OBSERVATION]** The precomputed comparisons report 6 previous_skill wins, 1 current_skill win, and 1 regression tie (eval #8). The comparator favored current_skill on eval #5 (redis-savings-number), where current_skill scored 1.00 versus 0.50 without_skill; it tied the variants on eval #8 (float-test-holdback).
- **[OBSERVATION]** The benchmark.contradictions view is empty: no eval met the derived threshold for a material disagreement between grader pass rates and blind comparator preference.
- **[OBSERVATION]** The precomputed skill_feedback_rollup.by_impact_items view contains no blocking, major, or minor items; feedback totals are zero in all four tracked categories.
