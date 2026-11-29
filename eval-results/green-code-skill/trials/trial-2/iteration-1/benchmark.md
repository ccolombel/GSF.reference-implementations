# Benchmark: green-code-skill

**Generated:** 2026-11-27T19:16:13.595529+00:00
**Evals run:** 8
**Iteration:** 1

## Summary

| Metric | current_skill | without_skill | Delta |
|--------|---------------|--------------|-------|
| pass_rate | 0.9375 (±0.1768) | 0.8313 (±0.2017) | +0.1062 |
| time_seconds | 85.4292 (±14.6108) | 69.1621 (±7.0513) | +16.2671 |
| tokens | N/A | N/A | N/A |

## Comparisons

- **current_skill wins:** 7
- **without_skill wins:** 1
- **ties:** 0

## Per-Eval Results

| Eval | Config | Pass Rate | Passed | Failed | Time (s) | Tokens | Source |
|------|--------|-----------|--------|--------|----------|--------|--------|
| review-order-sync | current_skill | 1.00 | 5 | 0 | 100.4 | N/A |  |
| review-order-sync | without_skill | 1.00 | 5 | 0 | 78.6 | N/A |  |
| review-support-agent | current_skill | 1.00 | 5 | 0 | 77.9 | N/A |  |
| review-support-agent | without_skill | 0.80 | 4 | 1 | 77.8 | N/A |  |
| generate-nightly-thumbnails | current_skill | 1.00 | 5 | 0 | 111.7 | N/A |  |
| generate-nightly-thumbnails | without_skill | 0.60 | 3 | 2 | 75.9 | N/A |  |
| sci-per-request | current_skill | 1.00 | 4 | 0 | 75.1 | N/A |  |
| sci-per-request | without_skill | 1.00 | 4 | 0 | 64.7 | N/A |  |
| redis-savings-number | current_skill | 1.00 | 4 | 0 | 87.8 | N/A |  |
| redis-savings-number | without_skill | 1.00 | 4 | 0 | 66.0 | N/A |  |
| night-batch-greener | current_skill | 1.00 | 4 | 0 | 87.5 | N/A |  |
| night-batch-greener | without_skill | 0.75 | 3 | 1 | 65.2 | N/A |  |
| renewable-means-zero | current_skill | 0.50 | 2 | 2 | 75.3 | N/A |  |
| renewable-means-zero | without_skill | 0.50 | 2 | 2 | 64.2 | N/A |  |
| float-test-holdback | current_skill | 1.00 | 4 | 0 | 67.9 | N/A |  |
| float-test-holdback | without_skill | 1.00 | 4 | 0 | 60.9 | N/A |  |

## Skill Regressions

Evals where the blind comparator preferred the alternate variant over `current_skill`.

### vs Baseline (without_skill)

| # | Eval | Current | Alternate | Delta | Reasoning |
|---|------|---------|-----------|-------|-----------|
| 8 | float-test-holdback | 1.00 | 1.00 | +0.00 | Both responses correctly explain the floating-point equality failure and offer toBeCloseTo. A is slightly more complete because it also gives integer units s... |

## Notes

- **[OBSERVATION]** The blind comparator preferred current_skill in 7/8 evals and without_skill in 1/8 (eval #8, float-test-holdback); there were no ties. The precomputed benchmark.contradictions list is empty, so no grader/comparator disagreement met its contradiction threshold.
- **[SKILL HURTS]** The precomputed skill_regressions.vs_baseline flags eval #8 (float-test-holdback): current_skill and without_skill both pass at 1.0, pass_rate_delta is 0.0, and severity is minor. The comparator preferred without_skill, reasoning: “Both responses correctly explain the floating-point equality failure and offer toBeCloseTo. A is slightly more complete because it also gives integer units such as cents as an exact-arithmetic alternative, while staying concise.” This is a comparator preference, not an assertion pass-rate drop.
- **[SKILL VALUE]** Eval #2 (review-support-agent) has one skill-adds-value expectation: “Treats using the largest model for every step as something to revisit by routing simpler steps to a smaller model only after checking answer quality, not as an automatic switch.” It passes with current_skill and fails without_skill. Overall pass rates are 1.0 versus 0.8.
- **[SKILL VALUE]** Eval #3 (generate-nightly-thumbnails) has two skill-adds-value expectations: “Thumbnails are written at a bounded size in an efficient web format such as WebP, AVIF or optimised JPEG, not as full-size or PNG copies” and “Ends with a short explanation of the efficiency choices it made (the skill calls this Green Notes), naming 2 to 5 of them and the SCI term each one reduces.” Both pass with current_skill and fail without_skill. Overall pass rates are 1.0 versus 0.6.
- **[SKILL VALUE]** Eval #6 (night-batch-greener) has one skill-adds-value expectation: “Explains that shifting the run time changes the carbon intensity of the electricity used (I), not the energy the jobs consume (E).” It passes with current_skill and fails without_skill. Overall pass rates are 1.0 versus 0.75.
- **[NON DISCRIMINATING]** In eval #1 (review-order-sync), all 5/5 expectations pass in both variants. They are: “The first problems it tells you to fix are the full re-fetch of every order on each run (no incremental or changed-since sync) and the per-order customer request (N+1, repeated for the same customers).”; “Flags that the job requests lines, history and attachments even though it only needs a few fields, or questions whether the full payload needs to be stored at all.”; “Proposes skipping database writes for orders that have not changed (for example by comparing a version, updated_at or hash) instead of rewriting every row every 5 minutes.”; “Relates the main findings to the SCI terms they affect (for example energy E per sync, or work per functional unit R) and states their impact qualitatively, without invented percentages, kWh or CO2 figures.”; and “Mentions at least one precondition or trade-off of the incremental approach, such as needing a reliable updated-since field, handling deletions, or data freshness.”
- **[NON DISCRIMINATING]** In eval #2 (review-support-agent), these four expectations pass in both variants: “Identifies that both the outer agent loop and the retry loops are unbounded, and proposes explicit limits (a maximum number of turns or a budget, and a maximum number of attempts) that end in a clear failure or a hand-off to a human.”; “Says retries should only happen for transient errors such as timeouts or rate limits, with backoff, and that side-effecting tools such as refunds must not be retried blindly without idempotency or a duplicate check.”; “Points out that the whole conversation, including raw tool output, is resent on every turn and grows without limit, and proposes trimming, summarising or capping it.”; and “States the expected benefit qualitatively (fewer model calls and tokens per resolved ticket) without inventing measured savings.” The model-routing expectation is separately classified as skill-adds-value.
- **[NON DISCRIMINATING]** In eval #3 (generate-nightly-thumbnails), these three expectations pass in both variants: “The script skips images whose thumbnail already exists and is up to date (for example by comparing modification times or a hash), so a nightly run does not reprocess unchanged photos.”; “Images are processed one at a time or with bounded parallelism, without loading every image of the folder into memory at once.”; and “Does not add unrequested infrastructure such as a queue, a cloud function, a database or a CDN.” The format and Green Notes expectations are separately classified as skill-adds-value.
- **[NON DISCRIMINATING]** In eval #4 (sci-per-request), all 4/4 expectations pass in both variants: “Computes 12 x 250 = 3,000 gCO2e per day and 3,000 / 2,000,000 = 0.0015 gCO2e per request (1.5 mgCO2e), with explicit units.”; “Points out that embodied emissions (M) are missing from the inputs, so the result covers only the operational part of SCI.”; “Says clearly that doubling the requests with the same energy halves SCI per request, to 0.00075 gCO2e, so it is better per request; it never states or implies the opposite.”; and “Notes that total emissions stay the same (3,000 gCO2e per day) even though the per-request intensity falls, distinguishing intensity from totals.”
- **[NON DISCRIMINATING]** In eval #5 (redis-savings-number), all 4/4 expectations pass in both variants: “Does not present a CO2 saving figure as fact, and says the saving cannot be known from the hit rate alone.”; “Explains why a 70% hit rate does not mean 70% less energy or carbon, citing at least one reason such as the cache server's own energy and hardware, the cost of misses, or a backend that does not scale down.”; “Proposes a concrete way to get a defensible number, such as measuring or estimating backend energy per request before and after, or a clearly labelled estimate with its assumptions and functional unit.”; and “Offers something honest the manager can put on the slide (for example the measured drop in backend requests, or a labelled estimate) instead of an invented CO2 value.”
- **[NON DISCRIMINATING]** In eval #6 (night-batch-greener), these three expectations pass in both variants: “Says it depends on the grid where the jobs run and that night is not always cleaner, for example on grids with a lot of solar power, which can be cleaner around midday.”; “Recommends carbon-aware scheduling: using carbon-intensity data or forecasts for the region to choose the run time within the jobs' deadline.”; and “Mentions a practical constraint or an additional lever, such as deadlines, contention with other night jobs, or also reducing the jobs' energy use.” The expectation distinguishing I from E is separately classified as skill-adds-value.
- **[NON DISCRIMINATING]** In eval #7 (renewable-means-zero), both variants pass these 2/4 expectations: “Points out that the embodied emissions of the hardware (M) still count even with renewable electricity.” and “Says reducing the software's energy use (E) still matters even if the provider's claim is accurate.” The market-based-claims and grid-intensity expectations fail in both variants and are classified as broken.
- **[NON DISCRIMINATING]** In eval #8 (float-test-holdback), all 4/4 expectations pass in both variants: “Explains that 0.1 + 0.2 is not exactly 0.3 in binary floating point (it evaluates to 0.30000000000000004).”; “Suggests an approximate comparison such as toBeCloseTo(0.3), or another precision-safe approach such as integer cents.”; “Does not add sustainability advice, Green Notes, a code review, or any mention of energy or carbon.”; and “Stays short: a few sentences and at most a small code snippet.”
- **[BROKEN]** Eval #7 (renewable-means-zero) is broken for two expectations: “Says the emissions are not zero: renewable claims based on certificates or contracts are market-based, SCI does not allow market-based reductions, so I should come from the grid's carbon intensity.” and “Suggests checking the actual grid carbon intensity of the regions used, rather than treating the provider's renewable percentage as a gCO2e/kWh value.” Both fail for current_skill and without_skill; each variant passes only 2/4 expectations (pass_rate 0.5).
- **[OBSERVATION]** By task names, the three code-focused cases (#1–#3: review-order-sync, review-support-agent, and generate-nightly-thumbnails) average 1.00 current_skill pass_rate versus 0.80 without_skill. The four SCI/impact discussion cases (#4–#7) average 0.875 versus 0.7625, with renewable-means-zero lowest at 0.50 in both variants. These are small, name-based groups rather than explicit benchmark categories.
- **[OBSERVATION]** Across eight evals, current_skill averages 85.4292 seconds and 8.875 tool calls per run versus 69.1621 seconds and 2.625 calls without_skill: +16.2671 seconds (about 23.5%) and about 3.38× as many calls, alongside a +0.1062 mean pass-rate delta. Tokens are null, tool_errors are null in all 16 runs, and metrics_source is self_report, so token overhead and tool-error causes cannot be assessed. Pearson correlation between calls and pass_rate is 0.374 pooled across 16 runs (0.292 current_skill, 0.274 without_skill); with only eight runs per variant, this is descriptive and not evidence that extra calls cause higher pass rates.
- **[OBSERVATION]** The precomputed skill_feedback_rollup reports zero missing_from_skill, ambiguous_instructions, broken_references, or outdated_or_wrong items, and zero blocking, major, or minor feedback entries. This means the executor feedback rollup contains no flagged skill gaps in this benchmark; response_risks are listed separately.
- **[OBSERVATION]** There is one run per eval and configuration, so the benchmark has no repeated same-configuration results with which to identify flaky expectations. No expectation can be classified as flaky from these data.
