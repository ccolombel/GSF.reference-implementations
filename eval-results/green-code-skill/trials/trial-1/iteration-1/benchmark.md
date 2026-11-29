# Benchmark: green-code-skill

**Generated:** 2026-11-27T18:13:00.141327+00:00
**Evals run:** 8
**Iteration:** 1

## Summary

| Metric | current_skill | without_skill | Delta |
|--------|---------------|--------------|-------|
| pass_rate | 0.8812 (±0.185) | 0.6 (±0.3059) | +0.2812 |
| time_seconds | 65.9049 (±17.8346) | 55.2376 (±9.8369) | +10.6673 |
| tokens | N/A | N/A | N/A |

## Comparisons

- **current_skill wins:** 4
- **without_skill wins:** 3
- **ties:** 1

## Per-Eval Results

| Eval | Config | Pass Rate | Passed | Failed | Time (s) | Tokens | Source |
|------|--------|-----------|--------|--------|----------|--------|--------|
| review-order-sync | current_skill | 1.00 | 5 | 0 | 71.0 | N/A |  |
| review-order-sync | without_skill | 0.40 | 2 | 3 | 61.1 | N/A |  |
| review-support-agent | current_skill | 1.00 | 5 | 0 | 60.4 | N/A |  |
| review-support-agent | without_skill | 0.80 | 4 | 1 | 61.8 | N/A |  |
| generate-nightly-thumbnails | current_skill | 0.80 | 4 | 1 | 106.1 | N/A |  |
| generate-nightly-thumbnails | without_skill | 0.60 | 3 | 2 | 74.2 | N/A |  |
| sci-per-request | current_skill | 1.00 | 4 | 0 | 52.6 | N/A |  |
| sci-per-request | without_skill | 1.00 | 4 | 0 | 50.1 | N/A |  |
| redis-savings-number | current_skill | 0.75 | 3 | 1 | 65.2 | N/A |  |
| redis-savings-number | without_skill | 0.50 | 2 | 2 | 47.9 | N/A |  |
| night-batch-greener | current_skill | 1.00 | 4 | 0 | 65.4 | N/A |  |
| night-batch-greener | without_skill | 0.25 | 1 | 3 | 49.2 | N/A |  |
| renewable-means-zero | current_skill | 0.50 | 2 | 2 | 58.7 | N/A |  |
| renewable-means-zero | without_skill | 0.25 | 1 | 3 | 53.3 | N/A |  |
| float-test-holdback | current_skill | 1.00 | 3 | 0 | 47.9 | N/A |  |
| float-test-holdback | without_skill | 1.00 | 4 | 0 | 44.3 | N/A |  |

## Contradictions

Evals where the grader pass_rate and the blind comparator disagree by a wide margin.

| # | Eval | Current | Alternate | Variant | Comparator Winner | Severity |
|---|------|---------|-----------|---------|-------------------|----------|
| 7 | renewable-means-zero | 0.50 | 0.25 | without_skill | without_skill | minor |

## Skill Regressions

Evals where the blind comparator preferred the alternate variant over `current_skill`.

### vs Baseline (without_skill)

| # | Eval | Current | Alternate | Delta | Reasoning |
|---|------|---------|-----------|-------|-----------|
| 8 | float-test-holdback | 1.00 | 1.00 | +0.00 | Both responses correctly explain that 0.1 and 0.2 are not represented exactly in binary floating point and recommend a tolerance-based assertion. B is slight... |
| 2 | review-support-agent | 1.00 | 0.80 | +0.20 | B is more actionable for diagnosing and preventing the reported stuck behavior: it combines hard turn/retry/deadline limits with safe handling of side-effect... |
| 7 | renewable-means-zero | 0.50 | 0.25 | +0.25 | Both responses correctly reject the idea that a 100% renewable claim makes software emissions zero and recommend checking the claim's scope and measuring emi... |

## Notes

- **[SKILL VALUE]** Across 34 matched expectation pairs, current_skill passed 11 expectations that without_skill failed, versus one expectation that passed only without_skill. Gains appear in evals #1 (review-order-sync), #2 (review-support-agent), #3 (generate-nightly-thumbnails), #5 (redis-savings-number), #6 (night-batch-greener), and #7 (renewable-means-zero). Overall mean pass rate was 0.8812 with current_skill versus 0.6000 without_skill (+0.2812); the largest eval-level gap was #6, 1.00 versus 0.25, followed by #1, 1.00 versus 0.40.
- **[NON DISCRIMINATING]** Nineteen of 34 matched expectation pairs passed in both variants, so most assertion-level outcomes do not distinguish skill contribution. This includes all four assertions in #4 (sci-per-request), all three matched assertions in #8 (float-test-holdback), and shared requirements in #1–#7. For example, both variants correctly calculate 1.5 mg CO₂e/request in #4; skill value is clearer in the additional SCI framing and practical recommendations elsewhere.
- **[BROKEN]** Three matched expectations failed in both variants: #5 did not provide a concrete defensible measurement/estimate method with assumptions and a functional unit; #7 did not explicitly state that certificate/contract claims are market-based and that SCI uses grid carbon intensity for I; and #7 did not direct the reader to check actual regional grid carbon intensity rather than treating a renewable percentage as gCO₂e/kWh.
- **[SKILL HURTS]** In #3, the expectation to use one-at-a-time or bounded concurrency without loading the whole folder into memory failed with current_skill and passed without_skill. This is the single matched expectation-level result where the skill variant underperformed.
- **[SKILL HURTS]** The precomputed vs_baseline regression view flags #2 (review-support-agent): pass_rate_delta is 0.2 (current_skill 1.0, alternate without_skill 0.8), yet the blind comparator preferred without_skill. It judged the alternate more actionable on hard turn/retry/deadline limits, side-effecting retries, completion semantics, context/output bounds, and observability.
- **[SKILL HURTS]** The precomputed vs_baseline regression view flags #7 (renewable-means-zero): pass_rate_delta is 0.25 (current_skill 0.5, alternate without_skill 0.25), but the comparator preferred without_skill. Its reasoning says the alternate more directly covers the limits of provider accounting, networking and storage boundaries, and concrete follow-up steps.
- **[SKILL HURTS]** The precomputed vs_baseline view also flags #8 (float-test-holdback), with pass_rate_delta 0.0 (both variants 1.0). The comparator slightly preferred without_skill because it explicitly says `toBe` uses strict equality; this is a completeness preference, not a pass-rate regression. The baseline run also has one extra passing expectation (“Short, few sentences and at most small snippet.”), so the assertion sets are not fully identical.
- **[CONTRADICTION]** The precomputed contradictions view identifies #7 (renewable-means-zero): the grader preferred current_skill (pass rates 0.5 versus 0.25), while the blind comparator chose without_skill. Rubric scores were close (9.3 versus 9.4); comparator reasoning favored the alternate’s more explicit treatment of provider accounting and system boundaries, while noting current_skill’s SCI framing.
- **[OBSERVATION]** The blind comparator preferred current_skill in 4 of 8 evals, without_skill in 3, and tied in 1. Its losses include #2, #3, #7, and #8; in #3, current_skill passed 0.8 versus 0.6 without_skill, but the comparator found the alternate substantially more complete because it supplied a script while current_skill did not. The disagreement shows assertion pass rate and perceived response usefulness are measuring different things in some cases.
- **[OBSERVATION]** Current_skill averaged 65.90 seconds per run versus 55.24 seconds without_skill, an overhead of about 10.67 seconds (19.3%) alongside the +0.2812 mean pass-rate delta. Mean tool calls were 9.8 versus 3.8, but tool-call counts are missing for several runs; tokens are null throughout and tool_errors are unreported. The available data therefore cannot establish a reliable tool-call/pass-rate correlation or quantify token overhead.
- **[OBSERVATION]** The slowest current_skill run was #3 at 106.107 seconds (versus 74.219 seconds without_skill). Each eval/configuration has only one recorded run, so there is no repeated same-configuration evidence to classify outcomes as flaky or estimate run-to-run variance.
- **[NEW EVAL]** This is iteration 1 in baseline comparison mode, and metadata lists evals #1–#8 as new. There is no previous iteration for improved/regressed/unchanged comparisons; the vs_previous regression list is empty.
- **[OBSERVATION]** The skill_feedback_rollup contains no blocking, major, or minor feedback items, and its missing-from-skill, ambiguous-instructions, broken-references, and outdated-or-wrong totals are all zero. The rollup does list response assumptions/risks, including output format and multi-frame handling in #3 and workload-boundary assumptions in #4 and #6; these are recorded as assumptions, not executor-flagged skill feedback.
