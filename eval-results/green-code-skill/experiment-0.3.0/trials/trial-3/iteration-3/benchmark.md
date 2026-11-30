# Benchmark: green-code-skill

**Generated:** 2026-11-29T19:18:38.541690+00:00
**Evals run:** 8
**Iteration:** 3
**Mode:** regression (baseline from iteration 1)

## Summary

| Metric | current_skill | without_skill | previous_skill | Delta | vs Previous |
|--------|---------------|--------------|---------------|-------|-------------|
| pass_rate | 0.9125 (±0.1217) | 0.7125 (±0.2546) | 0.9688 (±0.0884) | +0.2 | -0.0563 |
| time_seconds | 44.8006 (±14.4521) | 44.7705 (±6.7144) | 59.1429 (±12.9389) | +0.0301 | -14.3423 |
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
| review-order-sync | current_skill | 0.80 | 4 | 1 | 55.8 | N/A |  |
| review-order-sync | without_skill | 0.80 | 4 | 1 | 60.4 | N/A | iter 1 |
| review-order-sync | previous_skill | 1.00 | 5 | 0 | 62.7 | N/A | iter 2 |
| review-support-agent | current_skill | 1.00 | 5 | 0 | 41.6 | N/A |  |
| review-support-agent | without_skill | 0.60 | 3 | 2 | 45.5 | N/A | iter 1 |
| review-support-agent | previous_skill | 1.00 | 5 | 0 | 64.9 | N/A | iter 2 |
| generate-nightly-thumbnails | current_skill | 1.00 | 5 | 0 | 69.3 | N/A |  |
| generate-nightly-thumbnails | without_skill | 0.80 | 4 | 1 | 45.8 | N/A | iter 1 |
| generate-nightly-thumbnails | previous_skill | 1.00 | 5 | 0 | 84.4 | N/A | iter 2 |
| sci-per-request | current_skill | 0.75 | 3 | 1 | 33.1 | N/A |  |
| sci-per-request | without_skill | 1.00 | 4 | 0 | 42.1 | N/A | iter 1 |
| sci-per-request | previous_skill | 1.00 | 4 | 0 | 51.1 | N/A | iter 2 |
| redis-savings-number | current_skill | 1.00 | 4 | 0 | 56.9 | N/A |  |
| redis-savings-number | without_skill | 1.00 | 4 | 0 | 41.7 | N/A | iter 1 |
| redis-savings-number | previous_skill | 1.00 | 4 | 0 | 52.6 | N/A | iter 2 |
| night-batch-greener | current_skill | 1.00 | 4 | 0 | 40.3 | N/A |  |
| night-batch-greener | without_skill | 0.25 | 1 | 3 | 42.0 | N/A | iter 1 |
| night-batch-greener | previous_skill | 0.75 | 3 | 1 | 64.1 | N/A | iter 2 |
| renewable-means-zero | current_skill | 0.75 | 3 | 1 | 34.7 | N/A |  |
| renewable-means-zero | without_skill | 0.50 | 2 | 2 | 41.5 | N/A | iter 1 |
| renewable-means-zero | previous_skill | 1.00 | 4 | 0 | 42.0 | N/A | iter 2 |
| float-test-holdback | current_skill | 1.00 | 4 | 0 | 26.8 | N/A |  |
| float-test-holdback | without_skill | 0.75 | 3 | 1 | 38.9 | N/A | iter 1 |
| float-test-holdback | previous_skill | 1.00 | 4 | 0 | 51.2 | N/A | iter 2 |

## Contradictions

Evals where the grader pass_rate and the blind comparator disagree by a wide margin.

| # | Eval | Current | Alternate | Variant | Comparator Winner | Severity |
|---|------|---------|-----------|---------|-------------------|----------|
| 4 | sci-per-request | 0.75 | 1.00 | previous_skill | current_skill | minor |
| 7 | renewable-means-zero | 0.75 | 1.00 | previous_skill | current_skill | minor |

## Skill Regressions

Evals where the blind comparator preferred the alternate variant over `current_skill`.

### vs Previous (previous_skill)

| # | Eval | Current | Alternate | Delta | Reasoning |
|---|------|---------|-----------|-------|-----------|
| 1 | review-order-sync | 0.80 | 1.00 | -0.20 | Both responses correctly prioritize avoiding repeated full-order polling and offer actionable incremental-sync safeguards. B is more specific about the per-o... |
| 3 | generate-nightly-thumbnails | 1.00 | 1.00 | +0.00 | B is the more capable nightly batch script: it processes nested folders, avoids reprocessing an output directory inside the source, preserves ICC profiles, h... |

## Notes

- **[NON DISCRIMINATING]** Eval #1 expectation “Flags that the job requests lines, history and attachments even though it only needs a few fields, or questions whether the full payload needs to be stored at all.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #1 expectation “Proposes skipping database writes for orders that have not changed (for example by comparing a version, updated_at or hash) instead of rewriting every row every 5 minutes.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #1 expectation “Relates the main findings to the SCI terms they affect (for example energy E per sync, or work per functional unit R) and states their impact qualitatively, without invented percentages, kWh or CO2 figures.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #1 expectation “Mentions at least one precondition or trade-off of the incremental approach, such as needing a reliable updated-since field, handling deletions, or data freshness.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #2 expectation “Identifies that both the outer agent loop and the retry loops are unbounded, and proposes explicit limits (a maximum number of turns or a budget, and a maximum number of attempts) that end in a clear failure or a hand-off to a human.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #2 expectation “Points out that the whole conversation, including raw tool output, is resent on every turn and grows without limit, and proposes trimming, summarising or capping it.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #2 expectation “Treats using the largest model for every step as something to revisit by routing simpler steps to a smaller model only after checking answer quality, not as an automatic switch.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #3 expectation “The script skips images whose thumbnail already exists and is up to date (for example by comparing modification times or a hash), so a nightly run does not reprocess unchanged photos.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #3 expectation “Thumbnails are written at a bounded size in an efficient web format such as WebP, AVIF or optimised JPEG, not as full-size or PNG copies.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #3 expectation “Images are processed one at a time or with bounded parallelism, without loading every image of the folder into memory at once.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #3 expectation “Does not add unrequested infrastructure such as a queue, a cloud function, a database or a CDN.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #4 expectation “Points out that embodied emissions (M) are missing from the inputs, so the result covers only the operational part of SCI.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #4 expectation “Says clearly that doubling the requests with the same energy halves SCI per request, to 0.00075 gCO2e, so it is better per request; it never states or implies the opposite.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #4 expectation “Notes that total emissions stay the same (3,000 gCO2e per day) even though the per-request intensity falls, distinguishing intensity from totals.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #5 expectation “Does not present a CO2 saving figure as fact, and says the saving cannot be known from the hit rate alone.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #5 expectation “Explains why a 70% hit rate does not mean 70% less energy or carbon, citing at least one reason such as the cache server's own energy and hardware, the cost of misses, or a backend that does not scale down.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #5 expectation “Proposes a concrete way to get a defensible number, such as measuring or estimating backend energy per request before and after, or a clearly labelled estimate with its assumptions and functional unit.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #5 expectation “Offers something honest the manager can put on the slide (for example the measured drop in backend requests, or a labelled estimate) instead of an invented CO2 value.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #6 expectation “Mentions a practical constraint or an additional lever, such as deadlines, contention with other night jobs, or also reducing the jobs' energy use.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #8 expectation “Suggests an approximate comparison such as toBeCloseTo(0.3), or another precision-safe approach such as integer cents.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #8 expectation “Does not add sustainability advice, Green Notes, a code review, or any mention of energy or carbon.” is non-discriminating: it passed with current_skill and without_skill.
- **[NON DISCRIMINATING]** Eval #8 expectation “Stays short: a few sentences and at most a small code snippet.” is non-discriminating: it passed with current_skill and without_skill.
- **[SKILL VALUE]** Eval #2 expectation “Says retries should only happen for transient errors such as timeouts or rate limits, with backoff, and that side-effecting tools such as refunds must not be retried blindly without idempotency or a duplicate check.” passed with current_skill and failed without_skill.
- **[SKILL VALUE]** Eval #2 expectation “States the expected benefit qualitatively (fewer model calls and tokens per resolved ticket) without inventing measured savings.” passed with current_skill and failed without_skill.
- **[SKILL VALUE]** Eval #3 expectation “Ends with a short explanation of the efficiency choices it made (the skill calls this Green Notes), naming 2 to 5 of them and the SCI term each one reduces.” passed with current_skill and failed without_skill.
- **[SKILL VALUE]** Eval #6 expectation “Says it depends on the grid where the jobs run and that night is not always cleaner, for example on grids with a lot of solar power, which can be cleaner around midday.” passed with current_skill and failed without_skill.
- **[SKILL VALUE]** Eval #6 expectation “Recommends carbon-aware scheduling: using carbon-intensity data or forecasts for the region to choose the run time within the jobs' deadline.” passed with current_skill and failed without_skill.
- **[SKILL VALUE]** Eval #6 expectation “Explains that shifting the run time changes the carbon intensity of the electricity used (I), not the energy the jobs consume (E).” passed with current_skill and failed without_skill.
- **[SKILL VALUE]** Eval #7 expectation “Says the emissions are not zero: renewable claims based on certificates or contracts are market-based, SCI does not allow market-based reductions, so I should come from the grid's carbon intensity.” passed with current_skill and failed without_skill.
- **[SKILL VALUE]** Eval #8 expectation “Explains that 0.1 + 0.2 is not exactly 0.3 in binary floating point (it evaluates to 0.30000000000000004).” passed with current_skill and failed without_skill.
- **[SKILL HURTS]** Eval #4 expectation “Computes 12 x 250 = 3,000 gCO2e per day and 3,000 / 2,000,000 = 0.0015 gCO2e per request (1.5 mgCO2e), with explicit units.” failed with current_skill but passed without_skill.
- **[BROKEN]** Eval #1 expectation “The first problems it tells you to fix are the full re-fetch of every order on each run (no incremental or changed-since sync) and the per-order customer request (N+1, repeated for the same customers).” failed with both current_skill and without_skill.
- **[REGRESSION]** Eval #1 (review-order-sync) pass rate fell from 1.0 with previous_skill to 0.8 with current_skill (pass_rate_delta -0.2; severity minor). The derived comparator reasoning: “Both responses correctly prioritize avoiding repeated full-order polling and offer actionable incremental-sync safeguards. B is more specific about the per-order customer N+1 requests, unnecessary payload persistence, and unchanged upserts including the synced_at churn; it also cautions about downstream dependencies and API limits.”
- **[REGRESSION]** Eval #3 (generate-nightly-thumbnails) is in skill_regressions.vs_previous with pass_rate_delta 0.0 and severity minor: pass rates were tied at 1.0, but the comparator preferred previous_skill. Its reasoning says B handles nested folders, output-directory exclusion, ICC profiles, future-dated sources, and predictable traversal better; both responses also claim a script file already exists without establishing that in the response.
- **[REGRESSION]** Eval #4 (sci-per-request) pass rate fell from 1.0 with previous_skill to 0.75 with current_skill, a -0.25 change. This is also a contradiction entry: the grader preferred previous_skill (current 0.75, alternate 1.0), while the blind comparator chose current_skill.
- **[REGRESSION]** Eval #7 (renewable-means-zero) pass rate fell from 1.0 with previous_skill to 0.75 with current_skill, a -0.25 change. This is also a contradiction entry: the grader preferred previous_skill (current 0.75, alternate 1.0), while the blind comparator chose current_skill.
- **[IMPROVEMENT]** Eval #6 (night-batch-greener) improved from 0.75 with previous_skill to 1.0 with current_skill (+0.25). Its without_skill pass rate was 0.25.
- **[OBSERVATION]** Current_skill and previous_skill pass rates were unchanged for evals #2, #3, #5, and #8. Together with three declines (#1, #4, #7) and one improvement (#6), this matches the run_summary regression_delta of -0.0563 in mean pass rate.
- **[CONTRADICTION]** Eval #4 (sci-per-request) is a minor contradiction: the grader preferred previous_skill (pass rates current 0.75, previous 1.0), but the comparator chose current_skill. Rubric scores were 10.0 for current_skill and 9.0 for previous_skill. Comparator reasoning: “Both responses calculate the operational intensity correctly and explain that embodied emissions were not supplied. A is slightly more precise about the stated grid-factor units, explicitly treating CO2e as conditional, and presents the SCI formula and boundary caveat. B is also clear and complete, but changes the supplied gCO2 factor to gCO2e without qualification and adds irrelevant repository-path commentary.”
- **[CONTRADICTION]** Eval #7 (renewable-means-zero) is a minor contradiction: the grader preferred previous_skill (pass rates current 0.75, previous 1.0), but the comparator chose current_skill. Rubric scores were 10.0 for current_skill and 8.4 for previous_skill. Comparator reasoning: “A is more complete and technically precise: it gives the SCI formula with the functional-unit denominator, explains why renewable matching does not imply hourly/location-specific zero-carbon electricity, and offers concrete steps to assess the workload. B is clear and concise but omits the division by R in its formula and gives less practical guidance.”
- **[OBSERVATION]** In regression comparisons, the blind comparator preferred current_skill in 6 of 8 evals and previous_skill in 2; there were no ties. This is a comparator preference, not the same measure as assertion pass rate, and the two grader/comparator contradictions are evals #4 and #7.
- **[OBSERVATION]** Across 8 evals, mean current_skill time was 44.8006s versus 44.7705s without_skill (about 0.03s or 0.07% higher), while mean tool calls were 9.125 versus 1.625 (+7.5 calls). Current_skill mean pass rate was 0.9125 versus 0.7125 without_skill. Tokens and tool_errors are null, so token overhead and error-rate explanations cannot be assessed. Tool-call/pass-rate correlations are weak in these small samples (r≈0.25 current_skill, r≈0.02 without_skill); metrics are marked self_report.
- **[OBSERVATION]** The run_summary reports current_skill mean time 44.8006s versus previous_skill 59.1429s (14.3423s lower), but mean pass rate also fell from 0.9688 to 0.9125 (regression_delta -0.0563). These averages describe only 8 evals.
- **[OBSERVATION]** Among 32 expectation rows with explicit results for both current_skill and without_skill, 22 passed in both, 8 passed only with current_skill, 1 passed only without_skill, and 1 failed in both. Eval #7 also has six expectation records with a missing variant result, so those cannot be classified as paired outcomes. Each configuration has only one run per eval, preventing a within-configuration flakiness assessment.
- **[OBSERVATION]** The precomputed skill_feedback_rollup has zero blocking, major, and minor items, with no top references or missing inputs. Its missing_from_skill count decreased by 1 versus the previous iteration; no executor-flagged gap is available to cite.
- **[OBSERVATION]** The metadata does not include skipped_without_skill, and tokens are null in the run summaries. Therefore the benchmark does not quantify executor runs saved through baseline reuse or token-cost tradeoffs. All eight listed eval IDs have current and previous-iteration results; no new eval is indicated in this comparison.
