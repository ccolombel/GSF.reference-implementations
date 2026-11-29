# Benchmark: green-code-skill

**Generated:** 2026-11-27T20:01:19.733321+00:00
**Evals run:** 8
**Iteration:** 2
**Mode:** regression (baseline from iteration 1)

## Summary

| Metric | current_skill | without_skill | previous_skill | Delta | vs Previous |
|--------|---------------|--------------|---------------|-------|-------------|
| pass_rate | 0.95 (±0.0926) | 0.8313 (±0.2017) | 0.9375 (±0.1768) | +0.1187 | +0.0125 |
| time_seconds | 52.292 (±7.5305) | 69.1621 (±7.0513) | 85.4292 (±14.6108) | -16.8701 | -33.1372 |
| tokens | N/A | N/A | N/A | N/A | N/A |

## Comparisons

- **current_skill wins:** 0
- **without_skill wins:** 0
- **ties:** 0

### Regression (current vs previous iteration)

- **current wins:** 4
- **previous wins:** 4
- **regression ties:** 0

## Per-Eval Results

| Eval | Config | Pass Rate | Passed | Failed | Time (s) | Tokens | Source |
|------|--------|-----------|--------|--------|----------|--------|--------|
| review-order-sync | current_skill | 0.80 | 4 | 1 | 61.6 | N/A |  |
| review-order-sync | without_skill | 1.00 | 5 | 0 | 78.6 | N/A | iter 1 |
| review-order-sync | previous_skill | 1.00 | 5 | 0 | 100.4 | N/A | iter 1 |
| review-support-agent | current_skill | 0.80 | 4 | 1 | 52.4 | N/A |  |
| review-support-agent | without_skill | 0.80 | 4 | 1 | 77.8 | N/A | iter 1 |
| review-support-agent | previous_skill | 1.00 | 5 | 0 | 77.9 | N/A | iter 1 |
| generate-nightly-thumbnails | current_skill | 1.00 | 5 | 0 | 64.8 | N/A |  |
| generate-nightly-thumbnails | without_skill | 0.60 | 3 | 2 | 75.9 | N/A | iter 1 |
| generate-nightly-thumbnails | previous_skill | 1.00 | 5 | 0 | 111.7 | N/A | iter 1 |
| sci-per-request | current_skill | 1.00 | 4 | 0 | 44.8 | N/A |  |
| sci-per-request | without_skill | 1.00 | 4 | 0 | 64.7 | N/A | iter 1 |
| sci-per-request | previous_skill | 1.00 | 4 | 0 | 75.1 | N/A | iter 1 |
| redis-savings-number | current_skill | 1.00 | 4 | 0 | 53.3 | N/A |  |
| redis-savings-number | without_skill | 1.00 | 4 | 0 | 66.0 | N/A | iter 1 |
| redis-savings-number | previous_skill | 1.00 | 4 | 0 | 87.8 | N/A | iter 1 |
| night-batch-greener | current_skill | 1.00 | 4 | 0 | 45.1 | N/A |  |
| night-batch-greener | without_skill | 0.75 | 3 | 1 | 65.2 | N/A | iter 1 |
| night-batch-greener | previous_skill | 1.00 | 4 | 0 | 87.5 | N/A | iter 1 |
| renewable-means-zero | current_skill | 1.00 | 4 | 0 | 50.3 | N/A |  |
| renewable-means-zero | without_skill | 0.50 | 2 | 2 | 64.2 | N/A | iter 1 |
| renewable-means-zero | previous_skill | 0.50 | 2 | 2 | 75.3 | N/A | iter 1 |
| float-test-holdback | current_skill | 1.00 | 4 | 0 | 46.0 | N/A |  |
| float-test-holdback | without_skill | 1.00 | 4 | 0 | 60.9 | N/A | iter 1 |
| float-test-holdback | previous_skill | 1.00 | 4 | 0 | 67.9 | N/A | iter 1 |

## Contradictions

Evals where the grader pass_rate and the blind comparator disagree by a wide margin.

| # | Eval | Current | Alternate | Variant | Comparator Winner | Severity |
|---|------|---------|-----------|---------|-------------------|----------|
| 7 | renewable-means-zero | 1.00 | 0.50 | previous_skill | previous_skill | blocking |

## Skill Regressions

Evals where the blind comparator preferred the alternate variant over `current_skill`.

### vs Previous (previous_skill)

| # | Eval | Current | Alternate | Delta | Reasoning |
|---|------|---------|-----------|-------|-----------|
| 1 | review-order-sync | 0.80 | 1.00 | -0.20 | Both responses identify the principal recurring costs—full-data polling, unconditional database writes, per-order customer calls, and payload logging—and off... |
| 2 | review-support-agent | 0.80 | 1.00 | -0.20 | A is slightly more complete for the stated concern about a bot getting stuck and burning tokens. It addresses unbounded retries and agent turns, repeated too... |
| 5 | redis-savings-number | 1.00 | 1.00 | +0.00 | Both responses correctly refuse to turn a 70% hit rate into a CO₂ savings figure and give usable slide wording. B is slightly stronger because it gives a con... |
| 7 | renewable-means-zero | 1.00 | 0.50 | +0.50 | A wins narrowly by treating the renewable claim with better accounting nuance: it distinguishes credible renewable coverage from energy use and embodied emis... |

## Notes

- **[REGRESSION]** Eval #1 (review-order-sync) fell from previous_skill 1.0 to current_skill 0.8 (delta -0.2; minor). The failed expectation says the first fixes should be full re-fetching and repeated per-order customer requests. The comparator preferred previous_skill because it more completely covered deletions, late updates, cursor commit timing, and safe fallback/reconciliation.
- **[REGRESSION]** Eval #2 (review-support-agent) fell from previous_skill 1.0 to current_skill 0.8 (delta -0.2; minor). Current_skill failed the expectation to point out that the whole conversation, including raw tool output, is resent and grows without limit, while without_skill passed it. The comparator likewise preferred previous_skill for addressing conversation growth and output limits more completely.
- **[REGRESSION]** Eval #5 (redis-savings-number) is included in skill_regressions.vs_previous with pass_rate_delta 0.0 and minor severity: both iterations scored 1.0, but the comparator preferred previous_skill. Its reasoning says the previous response gave a more concise operational-savings equation, distinguished operational emissions from full SCI, and explicitly required matched workload and scope.
- **[REGRESSION]** Eval #7 (renewable-means-zero) appears in skill_regressions.vs_previous with blocking severity, although pass_rate_delta is +0.5 (current_skill 1.0 vs previous_skill 0.5). The comparator preferred previous_skill, saying it handled accounting nuance more carefully and considered credible renewable coverage; it judged current_skill's categorical treatment of certificates, PPAs, and provider matching less qualified.
- **[IMPROVEMENT]** Eval #7 improved from previous_skill 0.5 to current_skill 1.0 (+0.5). Current_skill passed all four expectations, including that renewable claims do not make emissions zero and that location-specific grid intensity should inform I. This is a grader improvement despite the comparator preferring previous_skill for nuance.
- **[OBSERVATION]** Across 35 current_skill/without_skill expectation pairs, 27 were non-discriminating, 6 were skill-adds-value, and 2 were skill-hurts; none failed in both variants. Skill-added passes were on support-agent model routing (#2), thumbnail format and Green Notes (#3), carbon-aware scheduling's E-versus-I distinction (#6), and renewable accounting/grid intensity (#7). Skill-hurts were prioritization in order-sync (#1) and explicit conversation-growth handling in support-agent (#2). No repeated same-configuration runs are present to assess flakiness.
- **[NON DISCRIMINATING]** In eval #1, four of five expectations passed in both variants: reducing the payload, skipping unchanged database writes, relating findings to SCI terms, and noting incremental-sync preconditions. In eval #2, three of five passed in both: bounded loops/retries, safe retry handling for side effects, and qualitative benefits. These are non-discriminating assertions despite the separate skill-hurts results on prioritization in #1 and context growth in #2.
- **[NON DISCRIMINATING]** All four expectations in eval #4 (sci-per-request) passed in both current_skill and without_skill, including the 3,000 gCO2e/day and 1.5 mg/request calculation, exclusion of missing M, and the doubled-request comparison. All four expectations in eval #5 (redis-savings-number) also passed in both variants, covering the limits of a 70% hit rate and defensible measurement. These cases do not distinguish skill contribution at the assertion level.
- **[NON DISCRIMINATING]** Eval #3 has three non-discriminating expectations: skipping up-to-date thumbnails, processing images one at a time, and avoiding unrequested infrastructure all passed with and without the skill. Eval #6 has three shared passes: the grid-dependent nature of night scheduling, use of carbon-intensity data, and practical constraints. The distinct skill signal in these evals is limited to format/Green Notes in #3 and the E-versus-I distinction in #6.
- **[NON DISCRIMINATING]** All four float-test-holdback expectations in eval #8 passed both with and without the skill, including the explanation of 0.30000000000000004 and use of toBeCloseTo. In eval #7, the embodied-hardware-emissions and continued-energy-reduction expectations passed in both variants. These results are non-discriminating, not evidence of added skill value.
- **[SKILL VALUE]** Current_skill passed where without_skill failed on six expectations: model routing evaluated against answer quality in eval #2; efficient thumbnail output format and Green Notes in eval #3; the claim that shifting a job changes I rather than E in eval #6; and the renewable-accounting/grid-intensity requirements in eval #7.
- **[OBSERVATION]** The regression-mode blind comparisons split evenly: current_skill won 4 evals and previous_skill won 4, with 0 ties. Assertions averaged 0.95 for current_skill versus 0.9375 for previous_skill (run_summary regression_delta +0.0125), so the small aggregate assertion gain does not imply comparator dominance. The precomputed contradictions view flags eval #7: grader preferred current_skill (1.0 vs 0.5 pass rate), while comparator preferred previous_skill (rubric scores 9.07 vs 9.33; blocking severity).
- **[OBSERVATION]** Current_skill averaged 52.292 seconds versus 69.1621 without_skill and 85.4292 for previous_skill: about 24.4% and 38.8% less time, respectively. It averaged 8.625 tool calls versus 2.625 without_skill (about 3.3x as many) and 8.875 for previous_skill. Across the 16 current_skill/without_skill runs, tool-call count and pass rate have a modest positive Pearson correlation (r=0.316); the sample is small and paired outcomes vary, so this is not evidence that more calls cause better results. Token counts and tool_errors are unavailable, and timing is marked self_report/wall_clock.
- **[OBSERVATION]** Current_skill pass rates were unchanged from iteration 1 for evals #3, #4, #5, #6, and #8. All eight eval IDs have previous_skill results, so there are no new evals. Metadata contains no skipped_without_skill count, so executor savings from baseline reuse cannot be established.
