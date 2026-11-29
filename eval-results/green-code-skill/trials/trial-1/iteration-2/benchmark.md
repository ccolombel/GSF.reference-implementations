# Benchmark: green-code-skill

**Generated:** 2026-11-27T19:55:28.446898+00:00
**Evals run:** 8
**Iteration:** 2
**Mode:** regression (baseline from iteration 1)

## Summary

| Metric | current_skill | without_skill | previous_skill | Delta | vs Previous |
|--------|---------------|--------------|---------------|-------|-------------|
| pass_rate | 0.9437 (±0.105) | 0.6 (±0.3059) | 0.8812 (±0.185) | +0.3437 | +0.0625 |
| time_seconds | 56.3546 (±13.261) | 55.2376 (±9.8369) | 65.9049 (±17.8346) | +1.117 | -9.5503 |
| tokens | N/A | N/A | N/A | N/A | N/A |

## Comparisons

- **current_skill wins:** 0
- **without_skill wins:** 0
- **ties:** 0

### Regression (current vs previous iteration)

- **current wins:** 6
- **previous wins:** 2
- **regression ties:** 0

## Per-Eval Results

| Eval | Config | Pass Rate | Passed | Failed | Time (s) | Tokens | Source |
|------|--------|-----------|--------|--------|----------|--------|--------|
| review-order-sync | current_skill | 1.00 | 5 | 0 | 58.4 | N/A |  |
| review-order-sync | without_skill | 0.40 | 2 | 3 | 61.1 | N/A | iter 1 |
| review-order-sync | previous_skill | 1.00 | 5 | 0 | 71.0 | N/A | iter 1 |
| review-support-agent | current_skill | 0.80 | 4 | 1 | 60.9 | N/A |  |
| review-support-agent | without_skill | 0.80 | 4 | 1 | 61.8 | N/A | iter 1 |
| review-support-agent | previous_skill | 1.00 | 5 | 0 | 60.4 | N/A | iter 1 |
| generate-nightly-thumbnails | current_skill | 1.00 | 5 | 0 | 85.4 | N/A |  |
| generate-nightly-thumbnails | without_skill | 0.60 | 3 | 2 | 74.2 | N/A | iter 1 |
| generate-nightly-thumbnails | previous_skill | 0.80 | 4 | 1 | 106.1 | N/A | iter 1 |
| sci-per-request | current_skill | 1.00 | 4 | 0 | 54.3 | N/A |  |
| sci-per-request | without_skill | 1.00 | 4 | 0 | 50.1 | N/A | iter 1 |
| sci-per-request | previous_skill | 1.00 | 4 | 0 | 52.6 | N/A | iter 1 |
| redis-savings-number | current_skill | 1.00 | 4 | 0 | 53.1 | N/A |  |
| redis-savings-number | without_skill | 0.50 | 2 | 2 | 47.9 | N/A | iter 1 |
| redis-savings-number | previous_skill | 0.75 | 3 | 1 | 65.2 | N/A | iter 1 |
| night-batch-greener | current_skill | 1.00 | 4 | 0 | 47.2 | N/A |  |
| night-batch-greener | without_skill | 0.25 | 1 | 3 | 49.2 | N/A | iter 1 |
| night-batch-greener | previous_skill | 1.00 | 4 | 0 | 65.4 | N/A | iter 1 |
| renewable-means-zero | current_skill | 0.75 | 3 | 1 | 50.1 | N/A |  |
| renewable-means-zero | without_skill | 0.25 | 1 | 3 | 53.3 | N/A | iter 1 |
| renewable-means-zero | previous_skill | 0.50 | 2 | 2 | 58.7 | N/A | iter 1 |
| float-test-holdback | current_skill | 1.00 | 4 | 0 | 41.4 | N/A |  |
| float-test-holdback | without_skill | 1.00 | 4 | 0 | 44.3 | N/A | iter 1 |
| float-test-holdback | previous_skill | 1.00 | 3 | 0 | 47.9 | N/A | iter 1 |

## Contradictions

Evals where the grader pass_rate and the blind comparator disagree by a wide margin.

| # | Eval | Current | Alternate | Variant | Comparator Winner | Severity |
|---|------|---------|-----------|---------|-------------------|----------|
| 5 | redis-savings-number | 1.00 | 0.75 | previous_skill | previous_skill | minor |

## Skill Regressions

Evals where the blind comparator preferred the alternate variant over `current_skill`.

### vs Previous (previous_skill)

| # | Eval | Current | Alternate | Delta | Reasoning |
|---|------|---------|-----------|-------|-----------|
| 3 | generate-nightly-thumbnails | 1.00 | 0.80 | +0.20 | A is the stronger fit for a recurring nightly job: it records source size and modification time along with thumbnail settings in an incremental manifest, so ... |
| 5 | redis-savings-number | 1.00 | 0.75 | +0.25 | Both responses correctly refuse to infer CO₂ savings from a roughly 70% hit rate and provide a practical measurement approach. B wins narrowly because its sl... |

## Notes

- **[SKILL VALUE]** Across 35 expectation checks, current_skill passed 13 that without_skill failed. The unique passes span review-order-sync (eval 1: incremental sync priorities and skipping unchanged writes), generate-nightly-thumbnails (eval 3: bounded efficient output and Green Notes), night-batch-greener (eval 6: carbon-aware scheduling and separating I from E), and renewable-means-zero (eval 7: rejecting market-based zero-emissions claims). Overall pass rate was 0.9437 with current_skill versus 0.6000 without_skill.
- **[NON DISCRIMINATING]** 20/35 expectations passed in both current_skill and without_skill, so they do not distinguish skill contribution. Examples include eval 4 #1, “Computes 12 x 250 = 3,000 gCO2e per day,” and eval 8 #3, “Does not add sustainability advice, Green Notes, a code review, or any mention of energy or carbon.”
- **[SKILL HURTS]** Eval 2 (review-support-agent) contains the only skill-hurts expectation: “Points out that the whole conversation, including raw tool output, is resent on every turn and grows without limit, and proposes trimming, summarizing, or otherwise bounding that history.” It failed with current_skill and passed without_skill. Current_skill scored 4/5 expectations (0.80), the same pass rate as without_skill.
- **[BROKEN]** Eval 7 (renewable-means-zero) has one broken expectation: “Says reducing the software's energy use (E) still matters even if the provider's claim is accurate.” It failed in both current_skill and without_skill; overall pass rates were 0.75 and 0.25 respectively.
- **[OBSERVATION]** No expectation is identifiable as flaky from these data: there is one current_skill and one without_skill result per eval, with previous_skill baseline runs for the iteration comparison, but no repeated same-configuration trials to establish within-configuration inconsistency.
- **[SKILL FEEDBACK]** The feedback rollup has one minor item: “Incremental sync guidance,” category missing_from_skill, tied to eval 1 (review-order-sync) and reference “references/patterns-development.md — Reduce transmitted data.” There are no blocking or major feedback items.
- **[CONTRADICTION]** The precomputed contradiction for eval 5 (redis-savings-number) is minor: grader preferred current_skill (pass rate 1.00 versus previous_skill 0.75), while the blind comparator preferred previous_skill (rubric scores 9.4 versus 10.0). The comparator said the previous response more carefully qualified whether the 70% hit-rate denominator meant requests or lookups and included avoided downstream work and network overhead in its measurement boundary.
- **[OBSERVATION]** Across the eight regression-mode blind comparisons, current_skill won 6 and previous_skill won 2, with no ties. The current_skill wins were evals 1, 2, 4, 6, 7, and 8; previous_skill won evals 3 and 5.
- **[REGRESSION]** Eval 2 (review-support-agent) regressed versus iteration 1: current_skill pass rate fell from 1.00 to 0.80, a -0.20 change. This is the only eval-level current_skill pass-rate decrease; evals 3, 5, and 7 improved, while 1, 4, 6, and 8 were unchanged.
- **[IMPROVEMENT]** Current_skill pass rate improved versus iteration 1 on eval 3 (generate-nightly-thumbnails), 0.80 to 1.00 (+0.20); eval 5 (redis-savings-number), 0.75 to 1.00 (+0.25); and eval 7 (renewable-means-zero), 0.50 to 0.75 (+0.25). The aggregate regression_delta is +0.0625 pass rate.
- **[REGRESSION]** The precomputed skill_regressions.vs_previous entry for eval 3 (generate-nightly-thumbnails) marks severity minor and comparator preference for previous_skill (pass_rate_delta +0.20; current 1.00, alternate 0.80). Its reasoning favors the previous response's settings-aware incremental manifest, GIF handling, and non-zero failure status. This comparator preference differs from the pass-rate direction: current_skill improved from 0.80 in iteration 1 to 1.00.
- **[REGRESSION]** The precomputed skill_regressions.vs_previous entry for eval 5 (redis-savings-number) marks severity minor and comparator preference for previous_skill (pass_rate_delta +0.25; current 1.00, alternate 0.75). Its reasoning favors more precise wording about the hit-rate denominator and measurement boundary. This comparator preference differs from the pass-rate direction: current_skill improved from 0.75 in iteration 1 to 1.00, and eval 5 is also listed in the grader-comparator contradictions.
- **[OBSERVATION]** Mean current_skill runtime was 56.3546s versus 55.2376s without_skill (+1.117s, about 2%); mean tool calls were 8.25 versus 3.8. For the eight current_skill runs, tool-call count and pass rate had weak negative Pearson correlation (r=-0.143), so this small sample shows no clear call-count/quality relationship. Token metrics are null, and tool_errors are unreported (null), not evidence of zero errors. The comparison uses self-reported execution metrics.
- **[OBSERVATION]** Overall current_skill pass rate rose from 0.8812 in iteration 1 to 0.9437 in iteration 2 (+0.0625), while mean runtime fell from 65.9049s to 56.3546s (-9.5503s). All eight eval IDs are present in both iterations; no new evals are indicated, and metadata contains no skipped_without_skill count. These aggregate changes are descriptive of this eight-eval set.

## Skill Feedback Rollup

- **missing_from_skill:** 1
- **ambiguous_instructions:** 0
- **broken_references:** 0
- **outdated_or_wrong:** 0
- **by impact:** blocking=0, major=0, minor=1

### Top flagged references

- `references/patterns-development.md — Reduce transmitted data` — 1 eval(s) (1)

### By Impact

#### Minor

- **Incremental sync guidance** — _missing_from_skill_ (evals: #1) [`references/patterns-development.md — Reduce transmitted data`]

