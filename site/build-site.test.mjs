import { test } from 'node:test';
import assert from 'node:assert/strict';
import { roleShares, perCaseTable, embedJson, checkPage, reportIndexHtml } from './build-site.mjs';

test('roleShares splits tokens by role and derives orchestration', () => {
  const shares = roleShares({
    session: { total_tokens: 1000 },
    eval_agents: [
      { role: 'executor', total_tokens: 400 },
      { role: 'grader', total_tokens: 300 },
      { role: 'comparator', total_tokens: 100 },
    ],
    other_agents: [{ label: 'Analyzer', total_tokens: 50 }],
  });
  assert.equal(shares.executor, 0.4);
  assert.equal(shares.grader, 0.3);
  assert.equal(shares.comparator, 0.1);
  assert.equal(shares.analyzer, 0.05);
  assert.equal(Math.round(shares.orchestration * 100) / 100, 0.15);
  assert.equal(shares.other, 0);
});

test('roleShares returns null without session totals', () => {
  assert.equal(roleShares({ session: {}, eval_agents: [], other_agents: [] }), null);
  assert.equal(roleShares(undefined), null);
});

const run = (evalId, configuration, results) => ({
  eval_id: evalId,
  eval_name: `case-${evalId}`,
  configuration,
  result: { passed: results.filter(Boolean).length, total: results.length },
  expectations: results.map((passed, i) => ({ text: `check ${i}`, passed })),
});

test('perCaseTable marks a case non-discriminating when both arms pass the same expectations', () => {
  const rows = perCaseTable([{
    runs: [
      run(1, 'current_skill', [true, true]), run(1, 'without_skill', [true, true]),
      run(2, 'current_skill', [true, false]), run(2, 'without_skill', [false, false]),
    ],
  }]);
  assert.deepEqual(rows.map((r) => [r.evalId, r.withSkill, r.withoutSkill, r.discriminating]), [
    [1, 'pass', 'pass', false],
    [2, 'partial', 'fail', true],
  ]);
});

test('perCaseTable takes with-skill from the newest run and without-skill from the baseline', () => {
  const rows = perCaseTable([
    { runs: [run(1, 'current_skill', [false]), run(1, 'without_skill', [false])] },
    { runs: [run(1, 'current_skill', [true])] },
  ]);
  assert.deepEqual([rows[0].withSkill, rows[0].withoutSkill, rows[0].discriminating], ['pass', 'fail', true]);
});

test('embedJson escapes a closing script tag', () => {
  const out = embedJson({ text: '</script><script>alert(1)</script>' });
  assert.ok(!out.includes('<'));
  assert.deepEqual(JSON.parse(out), { text: '</script><script>alert(1)</script>' });
});

test('checkPage flags an external script or stylesheet', () => {
  assert.equal(checkPage('<html><script src="https://cdn.example.com/x.js"></script></html>').length, 1);
  assert.equal(checkPage('<html><link rel="stylesheet" href="https://x/y.css"></html>').length, 1);
  assert.equal(checkPage('<style>@import url("https://x/y.css");</style>').length, 1);
  assert.deepEqual(checkPage('<html><a href="https://github.com/x">link</a><script>1</script></html>'), []);
});

test('checkPage flags a local user path', () => {
  assert.equal(checkPage('<p>/Users/someone/Perso/x</p>').length, 1);
  assert.deepEqual(checkPage('<p>/Users/Shared/gsf-evals/x</p>'), []);
});

test('trialSpread reports each trial plus mean, min and max of the pass rates', async () => {
  const { trialSpread } = await import('./build-site.mjs');
  const bench = (w, wo) => ({ run_summary: { current_skill: { pass_rate: { mean: w } }, without_skill: { pass_rate: { mean: wo } } } });
  const spread = trialSpread([
    { trial: 1, benchmark: bench(0.88, 0.60) },
    { trial: 2, benchmark: bench(0.80, 0.65) },
    { trial: 3, benchmark: bench(0.84, 0.55) },
  ]);
  assert.deepEqual(spread.rows.map((r) => [r.trial, r.withSkill, r.withoutSkill]), [[1, 0.88, 0.60], [2, 0.80, 0.65], [3, 0.84, 0.55]]);
  assert.equal(Math.round(spread.withSkill.mean * 100), 84);
  assert.deepEqual([spread.withSkill.min, spread.withSkill.max], [0.80, 0.88]);
  assert.deepEqual([spread.withoutSkill.min, spread.withoutSkill.max], [0.55, 0.65]);
  assert.deepEqual([Math.round(spread.delta.min * 100), Math.round(spread.delta.max * 100)], [15, 29]);
});

test('trialSpread returns null for fewer than two trials', async () => {
  const { trialSpread } = await import('./build-site.mjs');
  assert.equal(trialSpread([]), null);
});

test('perCaseAcrossTrials sums checks met per case for original, improved and without skill', async () => {
  const { perCaseAcrossTrials } = await import('./build-site.mjs');
  const r = (id, cfg, passed, total) => ({ eval_id: id, eval_name: `case-${id}`, configuration: cfg, result: { passed, total } });
  const trials = [
    { trial: 1, original: { runs: [r(7, 'current_skill', 2, 4), r(7, 'without_skill', 1, 4)] }, improved: { runs: [r(7, 'current_skill', 3, 4)] } },
    { trial: 2, original: { runs: [r(7, 'current_skill', 2, 4), r(7, 'without_skill', 2, 4)] }, improved: { runs: [r(7, 'current_skill', 4, 4)] } },
  ];
  assert.deepEqual(perCaseAcrossTrials(trials), [
    { evalId: 7, name: 'case-7', original: { passed: 4, total: 8 }, improved: { passed: 7, total: 8 }, without: { passed: 3, total: 8 } },
  ]);
});

test('trialSpread includes the improved skill when trials have it', async () => {
  const { trialSpread } = await import('./build-site.mjs');
  const bench = (w, wo) => ({ run_summary: { current_skill: { pass_rate: { mean: w } }, without_skill: { pass_rate: { mean: wo } } } });
  const spread = trialSpread([
    { trial: 1, benchmark: bench(0.88, 0.60), improved: bench(0.94, 0.60) },
    { trial: 2, benchmark: bench(0.80, 0.70), improved: bench(0.96, 0.70) },
  ]);
  assert.deepEqual(spread.rows.map((x) => x.improved), [0.94, 0.96]);
  assert.equal(Math.round(spread.improved.mean * 100), 95);
});

test('embedFonts replaces font placeholders with woff2 data URIs', async () => {
  const { embedFonts } = await import('./build-site.mjs');
  const { mkdtempSync, writeFileSync, mkdirSync } = await import('node:fs');
  const { join } = await import('node:path');
  const { tmpdir } = await import('node:os');
  const dir = mkdtempSync(join(tmpdir(), 'fonts-'));
  for (const [w, f] of [['regular', 'AmadeusNeueWeb-Regular'], ['medium', 'AmadeusNeueWeb-Medium'], ['bold', 'AmadeusNeueWeb-Bold']]) {
    mkdirSync(join(dir, w)); writeFileSync(join(dir, w, `${f}.woff2`), Buffer.from(w));
  }
  const out = embedFonts('a __FONT_REGULAR__ b __FONT_MEDIUM__ c __FONT_BOLD__', dir);
  assert.equal(out, `a data:font/woff2;base64,${Buffer.from('regular').toString('base64')} b data:font/woff2;base64,${Buffer.from('medium').toString('base64')} c data:font/woff2;base64,${Buffer.from('bold').toString('base64')}`);
  assert.ok(!embedFonts('x __FONT_REGULAR__', undefined).includes('__FONT_REGULAR__'));
});

test('reportIndexHtml lists one link per trial and points new readers to the Guide tab', () => {
  const html = reportIndexHtml(3);
  assert.equal((html.match(/<li><a href="trial-\d\/">Trial \d<\/a><\/li>/g) || []).length, 3);
  assert.ok(html.includes('<a href="trial-1/#guide">Guide</a>'));
  assert.ok(html.includes('New to evals?'));
  assert.ok(html.includes('<a href="../">Back to the overview</a>'));
});
