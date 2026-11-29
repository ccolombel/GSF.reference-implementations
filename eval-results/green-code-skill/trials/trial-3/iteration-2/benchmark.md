# Benchmark: green-code-skill

**Generated:** 2026-11-27T20:06:26.591170+00:00
**Evals run:** 8
**Iteration:** 2
**Mode:** regression (baseline from iteration 1)

## Summary

| Metric | current_skill | without_skill | previous_skill | Delta | vs Previous |
|--------|---------------|--------------|---------------|-------|-------------|
| pass_rate | 0.9688 (±0.0884) | 0.7125 (±0.2546) | 0.7937 (±0.2809) | +0.2563 | +0.1751 |
| time_seconds | 59.1429 (±12.9389) | 44.7705 (±6.7144) | 60.4642 (±11.1181) | +14.3724 | -1.3213 |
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
| review-order-sync | current_skill | 1.00 | 5 | 0 | 62.7 | N/A |  |
| review-order-sync | without_skill | 0.80 | 4 | 1 | 60.4 | N/A | iter 1 |
| review-order-sync | previous_skill | 1.00 | 5 | 0 | 72.9 | N/A | iter 1 |
| review-support-agent | current_skill | 1.00 | 5 | 0 | 64.9 | N/A |  |
| review-support-agent | without_skill | 0.60 | 3 | 2 | 45.5 | N/A | iter 1 |
| review-support-agent | previous_skill | 0.80 | 4 | 1 | 68.3 | N/A | iter 1 |
| generate-nightly-thumbnails | current_skill | 1.00 | 5 | 0 | 84.4 | N/A |  |
| generate-nightly-thumbnails | without_skill | 0.80 | 4 | 1 | 45.8 | N/A | iter 1 |
| generate-nightly-thumbnails | previous_skill | 0.80 | 4 | 1 | 77.8 | N/A | iter 1 |
| sci-per-request | current_skill | 1.00 | 4 | 0 | 51.1 | N/A |  |
| sci-per-request | without_skill | 1.00 | 4 | 0 | 42.1 | N/A | iter 1 |
| sci-per-request | previous_skill | 0.25 | 1 | 3 | 52.6 | N/A | iter 1 |
| redis-savings-number | current_skill | 1.00 | 4 | 0 | 52.6 | N/A |  |
| redis-savings-number | without_skill | 1.00 | 4 | 0 | 41.7 | N/A | iter 1 |
| redis-savings-number | previous_skill | 1.00 | 4 | 0 | 56.7 | N/A | iter 1 |
| night-batch-greener | current_skill | 0.75 | 3 | 1 | 64.1 | N/A |  |
| night-batch-greener | without_skill | 0.25 | 1 | 3 | 42.0 | N/A | iter 1 |
| night-batch-greener | previous_skill | 1.00 | 4 | 0 | 56.8 | N/A | iter 1 |
| renewable-means-zero | current_skill | 1.00 | 4 | 0 | 42.0 | N/A |  |
| renewable-means-zero | without_skill | 0.50 | 2 | 2 | 41.5 | N/A | iter 1 |
| renewable-means-zero | previous_skill | 0.50 | 2 | 2 | 51.5 | N/A | iter 1 |
| float-test-holdback | current_skill | 1.00 | 4 | 0 | 51.2 | N/A |  |
| float-test-holdback | without_skill | 0.75 | 3 | 1 | 38.9 | N/A | iter 1 |
| float-test-holdback | previous_skill | 1.00 | 4 | 0 | 47.1 | N/A | iter 1 |

## Contradictions

Evals where the grader pass_rate and the blind comparator disagree by a wide margin.

| # | Eval | Current | Alternate | Variant | Comparator Winner | Severity |
|---|------|---------|-----------|---------|-------------------|----------|
| 4 | sci-per-request | 1.00 | 0.25 | previous_skill | previous_skill | blocking |

## Skill Regressions

Evals where the blind comparator preferred the alternate variant over `current_skill`.

### vs Previous (previous_skill)

| # | Eval | Current | Alternate | Delta | Reasoning |
|---|------|---------|-----------|-------|-----------|
| 6 | night-batch-greener | 0.75 | 1.00 | -0.25 | B gives a more actionable comparison plan: hold reporting output constant, measure energy per report, pair it with location- and time-specific grid intensity... |
| 8 | float-test-holdback | 1.00 | 1.00 | +0.00 | Both responses correctly explain that binary floating-point makes the sum 0.30000000000000004 and recommend toBeCloseTo. A is the stronger answer because it ... |
| 4 | sci-per-request | 1.00 | 0.25 | +0.75 | Both responses calculate 3,000 g of daily operational emissions and 1.5 mg per request, correctly qualify that embodied emissions are missing, and explain th... |

## Notes

- **[OBSERVATION]** The blind comparator preferred current_skill on 5/8 evals and previous_skill on 3/8, with no ties. It preferred previous_skill on evals #4 (sci-per-request), #6 (night-batch-greener), and #8 (float-test-holdback).
- **[CONTRADICTION]** For sci-per-request, the grader favors current_skill (pass rate 1.0 versus previous_skill 0.25), but the blind comparator favors previous_skill (rubric scores 10.0 versus 9.4). The comparator says both responses calculate the same SCI values, while the previous response is clearer, more concise, and labels the result an estimate; it also notes current_skill's irrelevant missing-path comment.
- **[REGRESSION]** night-batch-greener declined from 1.0 to 0.75 pass rate (delta -0.25; severity minor). The comparator preferred the previous answer's actionable comparison plan—hold output constant, measure energy per report, pair it with location- and time-specific grid intensity, and account for overhead and latency. It said the current answer correctly notes that night is not inherently cleaner but adds irrelevant missing-file and metadata notes.
- **[REGRESSION]** For float-test-holdback, current and previous pass rates are both 1.0 (delta 0.0; severity minor), yet the comparator preferred previous_skill: it found that answer more focused, with a clearer explanation of Jest's exact comparison and no irrelevant missing-path comment. This is a comparator preference, not a pass-rate regression.
- **[REGRESSION]** For sci-per-request, the previous_skill pass rate is 0.25 versus current_skill at 1.0 (pass-rate delta +0.75; severity blocking), but the comparator still preferred previous_skill for clarity, concision, and its estimate caveat. This comparator regression signal conflicts with the grader's pass-rate result.
- **[IMPROVEMENT]** Current_skill pass rate improved on eval #2 review-support-agent (0.8→1.0, +0.20), #3 generate-nightly-thumbnails (0.8→1.0, +0.20), #4 sci-per-request (0.25→1.0, +0.75), and #7 renewable-means-zero (0.5→1.0, +0.50). The aggregate regression_delta is +0.1751.
- **[OBSERVATION]** Pass rates were unchanged from iteration 1 on eval #1 review-order-sync (1.0), #5 redis-savings-number (1.0), and #8 float-test-holdback (1.0). All eight evals have a prior-iteration counterpart; none are new.
- **[SKILL VALUE]** Among 32 expectations paired between current_skill and without_skill, 8 pass only with the skill and none pass only without it. Examples include eval #1 prioritizing full order re-fetch/N+1 problems, eval #2 restricting retries to transient errors and avoiding invented savings, eval #3 adding SCI-linked Green Notes, eval #6 distinguishing grid intensity from energy, eval #7 rejecting market-based renewable claims as SCI reductions, and eval #8 explaining binary floating-point representation.
- **[NON DISCRIMINATING]** 23/32 paired expectations are non-discriminating. Examples include eval #3's bounded image processing and no-unrequested-infrastructure requirements, eval #4's operational SCI arithmetic and embodied-emissions caveat, eval #5's refusal to infer carbon savings from cache hit rate, and eval #8's toBeCloseTo recommendation and concise-answer constraint.
- **[BROKEN]** Both variants fail the expectation: “Recommends carbon-aware scheduling: using carbon-intensity data or forecasts for the region to choose the run time within the jobs' deadline.” This is the sole broken expectation among the paired assertions.
- **[OBSERVATION]** Three current_skill expectations on eval #7 (renewable-means-zero)—about embodied emissions, continued energy reduction, and checking regional grid intensity—have no matching without_skill expectation text in the aggregate runs, so they cannot be classified as discriminating or non-discriminating.
- **[SKILL FEEDBACK]** Executor feedback flagged missing canonical URLs (or an explicit catalog-level citation rule) for agentic AI patterns including retry budgets, depth bounds, and provider prompt caching. Reference: references/patterns-ai-ml.md — Agentic AI workload patterns. The feedback is minor and cites eval #2.
- **[OBSERVATION]** Current_skill averaged 59.1429 seconds and 14 tool calls, versus 44.7705 seconds and 1.625 calls without_skill (+14.3724 seconds, about 32.1% longer). Compared with iteration 1, current_skill averaged 1.3213 seconds less runtime. Token counts are unavailable, and tool_errors are null in the run results, so neither token overhead nor tool-error rates can be assessed.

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

- **Add canonical URLs (or an explicit catalog-level citation rule) for agentic AI pattern entries such as retry budgets, depth bounds, and provider prompt caching.** — _missing_from_skill_ (evals: #2) [`references/patterns-ai-ml.md — Agentic AI workload patterns`]

