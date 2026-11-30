# Benchmark: green-code-skill

**Generated:** 2026-11-29T19:12:13.281605+00:00
**Evals run:** 8
**Iteration:** 3
**Mode:** regression (baseline from iteration 1)

## Summary

| Metric | current_skill | without_skill | previous_skill | Delta | vs Previous |
|--------|---------------|--------------|---------------|-------|-------------|
| pass_rate | 0.8938 (±0.1568) | 0.8313 (±0.2017) | 0.95 (±0.0926) | +0.0625 | -0.0562 |
| time_seconds | 79.4933 (±38.0204) | 69.1621 (±7.0513) | 52.292 (±7.5305) | +10.3312 | +27.2013 |
| tokens | N/A | N/A | N/A | N/A | N/A |

## Comparisons

- **current_skill wins:** 0
- **without_skill wins:** 0
- **ties:** 0

### Regression (current vs previous iteration)

- **current wins:** 5
- **previous wins:** 3
- **regression ties:** 0

## Per-Eval Results

| Eval | Config | Pass Rate | Passed | Failed | Time (s) | Tokens | Source |
|------|--------|-----------|--------|--------|----------|--------|--------|
| review-order-sync | current_skill | 0.80 | 4 | 1 | 70.6 | N/A |  |
| review-order-sync | without_skill | 1.00 | 5 | 0 | 78.6 | N/A | iter 1 |
| review-order-sync | previous_skill | 0.80 | 4 | 1 | 61.6 | N/A | iter 2 |
| review-support-agent | current_skill | 1.00 | 5 | 0 | 70.1 | N/A |  |
| review-support-agent | without_skill | 0.80 | 4 | 1 | 77.8 | N/A | iter 1 |
| review-support-agent | previous_skill | 0.80 | 4 | 1 | 52.4 | N/A | iter 2 |
| generate-nightly-thumbnails | current_skill | 0.60 | 3 | 2 | 74.7 | N/A |  |
| generate-nightly-thumbnails | without_skill | 0.60 | 3 | 2 | 75.9 | N/A | iter 1 |
| generate-nightly-thumbnails | previous_skill | 1.00 | 5 | 0 | 64.8 | N/A | iter 2 |
| sci-per-request | current_skill | 1.00 | 4 | 0 | 58.3 | N/A |  |
| sci-per-request | without_skill | 1.00 | 4 | 0 | 64.7 | N/A | iter 1 |
| sci-per-request | previous_skill | 1.00 | 4 | 0 | 44.8 | N/A | iter 2 |
| redis-savings-number | current_skill | 1.00 | 4 | 0 | 63.2 | N/A |  |
| redis-savings-number | without_skill | 1.00 | 4 | 0 | 66.0 | N/A | iter 1 |
| redis-savings-number | previous_skill | 1.00 | 4 | 0 | 53.3 | N/A | iter 2 |
| night-batch-greener | current_skill | 1.00 | 4 | 0 | 63.6 | N/A |  |
| night-batch-greener | without_skill | 0.75 | 3 | 1 | 65.2 | N/A | iter 1 |
| night-batch-greener | previous_skill | 1.00 | 4 | 0 | 45.1 | N/A | iter 2 |
| renewable-means-zero | current_skill | 0.75 | 3 | 1 | 62.8 | N/A |  |
| renewable-means-zero | without_skill | 0.50 | 2 | 2 | 64.2 | N/A | iter 1 |
| renewable-means-zero | previous_skill | 1.00 | 4 | 0 | 50.3 | N/A | iter 2 |
| float-test-holdback | current_skill | 1.00 | 4 | 0 | 172.7 | N/A |  |
| float-test-holdback | without_skill | 1.00 | 4 | 0 | 60.9 | N/A | iter 1 |
| float-test-holdback | previous_skill | 1.00 | 4 | 0 | 46.0 | N/A | iter 2 |

## Contradictions

Evals where the grader pass_rate and the blind comparator disagree by a wide margin.

| # | Eval | Current | Alternate | Variant | Comparator Winner | Severity |
|---|------|---------|-----------|---------|-------------------|----------|
| 7 | renewable-means-zero | 0.75 | 1.00 | previous_skill | current_skill | minor |

## Skill Regressions

Evals where the blind comparator preferred the alternate variant over `current_skill`.

### vs Previous (previous_skill)

| # | Eval | Current | Alternate | Delta | Reasoning |
|---|------|---------|-----------|-------|-----------|
| 3 | generate-nightly-thumbnails | 0.60 | 1.00 | -0.40 | A delivers a more consistently efficient thumbnail format by writing bounded WebP files, while B preserves the source format, including formats such as BMP o... |
| 1 | review-order-sync | 0.80 | 0.80 | +0.00 | Both responses identify the recurring full fetch, oversized payload, repeated customer requests, unconditional writes, and qualitative SCI effects without in... |
| 8 | float-test-holdback | 1.00 | 1.00 | +0.00 | Both responses correctly explain the binary floating-point issue, give the typical sum, recommend toBeCloseTo, avoid sustainability content, and stay brief. ... |

## Notes

- **[REGRESSION]** Eval #3 (generate-nightly-thumbnails) regressed from pass_rate 1.0 in iteration 2 to 0.6 in iteration 3 (delta -0.4, major in skill_regressions.vs_previous). The comparator preferred the previous skill because its output used bounded WebP files; iteration 3 preserved source formats and omitted the expected Green Notes. Both variants still skipped unchanged images, processed one at a time, and avoided unrequested infrastructure.
- **[IMPROVEMENT]** Eval #2 (review-support-agent) improved from previous_skill pass_rate 0.8 to current_skill 1.0 (+0.2). The current response passed all five assertions, including the guidance to consider smaller models only after checking answer quality; without_skill failed that assertion.
- **[REGRESSION]** For eval #1 (review-order-sync), skill_regressions.vs_previous records an unchanged pass_rate of 0.8 (delta 0.0), but the comparator narrowly preferred previous_skill. It specifically valued persisting the incremental-sync cursor only after successful writes and using an overlap window with idempotent writes for late updates.
- **[REGRESSION]** For eval #8 (float-test-holdback), skill_regressions.vs_previous records an unchanged pass_rate of 1.0 (delta 0.0), while the comparator slightly preferred previous_skill. Its rationale was that the previous response explicitly explained that toBe checks exact equality and gave the precise toBeCloseTo call plus an explicit-tolerance alternative.
- **[OBSERVATION]** Across the eight evals, current_skill improved on eval #2 (+0.2), regressed on eval #3 (-0.4), and was unchanged versus previous_skill on evals #1 and #4–#8. The aggregate run_summary regression_delta is -0.0562 pass_rate and +27.2013 seconds; mean current_skill pass_rate is 0.8938 versus 0.95 previously.
- **[COST SAVING]** All eight without_skill runs have source_iteration 1, indicating that iteration 3 reused the iteration-1 baseline rather than executing those variants again. This represents eight reused baseline runs (and approximately eight avoided executor runs); metadata does not include an explicit skipped_without_skill counter.
- **[NON DISCRIMINATING]** 27 of 35 expectations are non-discriminating: current_skill and without_skill both pass them. Examples include eval #4's exact SCI calculation (“Computes 12 x 250 = 3,000 gCO2e per day...”) and eval #8's floating-point explanation (“0.1 + 0.2 is not exactly 0.3 in binary floating point”). These assertions are passed by both variants in this single run.
- **[SKILL VALUE]** Four expectations passed with current_skill and failed without_skill: eval #2's guidance to route simpler steps to a smaller model only after checking quality; eval #6's distinction that shifting run time changes electricity intensity (I), not job energy (E); and eval #7's assertions that market-based renewable claims do not make SCI emissions zero and that actual regional grid intensity should be checked. These are expectation-level differences; overall skill_regressions.vs_baseline is empty.
- **[SKILL HURTS]** Two expectations passed without_skill but failed current_skill: eval #1 did not prioritize “the full re-fetch of every order ... and the per-order customer request (N+1)” as the first problems; eval #7 did not say that “reducing the software's energy use (E) still matters.” These are assertion-level skill-hurts signals, although the derived eval-level skill_regressions.vs_baseline list is empty.
- **[BROKEN]** In eval #3, both current_skill and without_skill fail the requirement that thumbnails use a bounded, efficient web format (“WebP, AVIF or optimised JPEG”) and the requirement to end with Green Notes naming efficiency choices and SCI terms. The previous_skill run passed both, so these failures also align with the iteration-3 regression.
- **[CONTRADICTION]** The derived contradiction for eval #7 (renewable-means-zero) is minor: the grader preferred previous_skill (pass_rate 1.0 versus current_skill 0.75), while the blind comparator preferred current_skill. Rubric scores were 10.0 for current_skill and 9.34 for previous_skill; the comparator said the previous response more explicitly distinguished market-based reporting from SCI's location-based intensity and explained the conditional zero-carbon operational term.
- **[OBSERVATION]** In regression comparisons, the blind comparator preferred current_skill in 5 of 8 evals, preferred previous_skill in 3, and tied in 0 (counts from benchmark.comparisons). This is a comparator preference distribution, not a current_skill-versus-without_skill A/B count.
- **[SKILL FEEDBACK]** The skill_feedback_rollup contains one minor missing_from_skill item from eval #2 (review-support-agent): “Provide canonical URLs for individual agentic AI patterns,” referenced at “references/patterns-ai-ml.md — Agentic AI workload patterns.” There are no blocking or major feedback items.
- **[OBSERVATION]** run_summary reports current_skill at 79.4933 seconds and 8.25 tool calls on average, versus without_skill at 69.1621 seconds and 2.625 calls; current_skill therefore used about 14.9% more time and 5.625 more calls on average. Versus previous_skill, current_skill was 27.2013 seconds slower on average. The current-run tool-call/pass-rate correlation is weakly negative (r=-0.13, n=8); eval #8 is a time outlier at 172.665 seconds despite passing 1.0. Tokens and tool_errors are null, and timing/tool counts are self-reported, so token overhead, error-rate effects, and strong causal claims cannot be assessed.
- **[OBSERVATION]** No expectation can be classified as flaky from these data: each eval has one current_skill run, and the without_skill values are reused from iteration 1. The benchmark therefore supports pass/fail differences but not within-configuration repeatability or non-determinism.

## Skill Feedback Rollup

- **missing_from_skill:** 1
- **ambiguous_instructions:** 0
- **broken_references:** 0
- **outdated_or_wrong:** 0
- **by impact:** blocking=0, major=0, minor=1

### Top flagged references

- `references/patterns-ai-ml.md — Agentic AI workload patterns` — 1 eval(s) (2)

### By Impact

#### Minor

- **Provide canonical URLs for individual agentic AI patterns.** — _missing_from_skill_ (evals: #2) [`references/patterns-ai-ml.md — Agentic AI workload patterns`]

