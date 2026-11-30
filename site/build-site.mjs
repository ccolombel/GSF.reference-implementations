#!/usr/bin/env node
// Build the self-contained roundtable page from eval data files.
//
// node site/build-site.mjs --summary <eval-summary.json> --item-id <id> --costs <costs.json>
//   --findings <findings.json> --usage <run-1 usage_summary.json> --results-dir <eval-results/<skill>>
//   [--report <report.html>] [--screenshots <dir>] [--hub-config <file>] [--triggers <dir>]
//   --out <dir> [--check]
//
// Every number on the page comes from these files; none is typed by hand.
import { cpSync, existsSync, mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { parseArgs } from 'node:util';

const ROLE_ALIASES = {
  executor: 'executor', grader: 'grader', comparator: 'comparator', analyzer: 'analyzer',
  runner: 'orchestration', 'skill eval runner': 'orchestration', 'skill-eval-runner': 'orchestration',
};

/** Share of session tokens per role; orchestration = main session minus all agents. */
export function roleShares(usage) {
  const total = usage?.session?.total_tokens;
  if (typeof total !== 'number' || total <= 0) return null;
  const sums = { executor: 0, grader: 0, comparator: 0, analyzer: 0, orchestration: 0, other: 0 };
  let agents = 0;
  for (const agent of [...(usage.eval_agents ?? []), ...(usage.other_agents ?? [])]) {
    const tokens = typeof agent.total_tokens === 'number' ? agent.total_tokens : 0;
    const role = ROLE_ALIASES[String(agent.role ?? agent.label ?? '').trim().toLowerCase()] ?? 'other';
    sums[role] += tokens;
    agents += tokens;
  }
  sums.orchestration += Math.max(0, total - agents);
  return Object.fromEntries(Object.entries(sums).map(([k, v]) => [k, v / total]));
}

const status = (run) => {
  if (!run) return null;
  const { passed, total } = run.result ?? {};
  if (!total) return null;
  return passed === total ? 'pass' : passed === 0 ? 'fail' : 'partial';
};

/** One row per eval: newest with-skill result, newest without-skill result, and whether they differ. */
export function perCaseTable(benchmarks) {
  const latest = new Map();
  for (const benchmark of benchmarks) {
    for (const run of benchmark?.runs ?? []) {
      if (run.configuration !== 'current_skill' && run.configuration !== 'without_skill') continue;
      const row = latest.get(run.eval_id) ?? { evalId: run.eval_id, name: run.eval_name };
      row[run.configuration] = run;
      latest.set(run.eval_id, row);
    }
  }
  const outcomes = (run) => JSON.stringify((run?.expectations ?? []).map((e) => [e.text, Boolean(e.passed)]));
  return [...latest.values()].sort((a, b) => a.evalId - b.evalId).map((row) => ({
    evalId: row.evalId,
    name: row.name,
    withSkill: status(row.current_skill),
    withoutSkill: status(row.without_skill),
    discriminating: Boolean(row.current_skill && row.without_skill)
      && outcomes(row.current_skill) !== outcomes(row.without_skill),
  }));
}

/** Pass rates across independent trials of the same skill version: every trial plus mean, min and max. */
export function trialSpread(trials) {
  const rows = trials.map(({ trial, benchmark, improved }) => ({
    trial,
    withSkill: benchmark?.run_summary?.current_skill?.pass_rate?.mean ?? null,
    withoutSkill: benchmark?.run_summary?.without_skill?.pass_rate?.mean ?? null,
    improved: improved?.run_summary?.current_skill?.pass_rate?.mean ?? null,
  })).filter((r) => typeof r.withSkill === 'number' && typeof r.withoutSkill === 'number');
  if (rows.length < 2) return null;
  const stats = (values) => ({ mean: values.reduce((a, b) => a + b, 0) / values.length, min: Math.min(...values), max: Math.max(...values) });
  return {
    rows,
    withSkill: stats(rows.map((r) => r.withSkill)),
    withoutSkill: stats(rows.map((r) => r.withoutSkill)),
    delta: stats(rows.map((r) => r.withSkill - r.withoutSkill)),
    improved: rows.every((r) => typeof r.improved === 'number') ? stats(rows.map((r) => r.improved)) : null,
  };
}

/** Checks met per case, summed over trials, for the original skill, the improved skill and no skill. */
export function perCaseAcrossTrials(trials) {
  const cases = new Map();
  const add = (benchmark, configuration, key) => {
    for (const run of benchmark?.runs ?? []) {
      if (run.configuration !== configuration) continue;
      const row = cases.get(run.eval_id) ?? { evalId: run.eval_id, name: run.eval_name, original: null, improved: null, without: null };
      const cell = row[key] ?? { passed: 0, total: 0 };
      cell.passed += run.result?.passed ?? 0;
      cell.total += run.result?.total ?? 0;
      row[key] = cell;
      cases.set(run.eval_id, row);
    }
  };
  for (const t of trials) {
    add(t.original, 'current_skill', 'original');
    add(t.original, 'without_skill', 'without');
    add(t.improved, 'current_skill', 'improved');
  }
  return [...cases.values()].sort((x, y) => x.evalId - y.evalId);
}

const FONT_FILES = { REGULAR: ['regular', 'AmadeusNeueWeb-Regular'], MEDIUM: ['medium', 'AmadeusNeueWeb-Medium'], BOLD: ['bold', 'AmadeusNeueWeb-Bold'] };

/** Replace __FONT_<WEIGHT>__ placeholders with woff2 data URIs (Amadeus Neue, from Design Factory). Without a font dir, placeholders become an empty data URI so the system font stack applies. */
export function embedFonts(html, fontDir) {
  return html.replace(/__FONT_(REGULAR|MEDIUM|BOLD)__/g, (_, weight) => {
    if (!fontDir) return 'data:font/woff2;base64,';
    const [folder, name] = FONT_FILES[weight];
    return `data:font/woff2;base64,${readFileSync(join(fontDir, folder, `${name}.woff2`)).toString('base64')}`;
  });
}

/** JSON safe to embed inside a <script> element. */
export function embedJson(data) {
  return JSON.stringify(data).replace(/</g, '\\u003c');
}

/** Problems that must block publishing: external resources or local user paths. */
// Landing page for the per-trial reports, with a pointer to each report's Guide tab for readers new to evals.
export function reportIndexHtml(trialCount) {
  const items = Array.from({ length: trialCount }, (_, i) => `<li><a href="trial-${i + 1}/">Trial ${i + 1}</a></li>`).join('');
  return '<!doctype html><meta charset="utf-8"><title>Eval reports</title>'
    + '<style>body{font:1.05rem/1.6 system-ui,sans-serif;max-width:40rem;margin:3rem auto;padding:0 1rem}</style>'
    + '<h1>skill-eval reports for green-code-skill</h1>'
    + '<p>One report per independent trial. Each shows run 1 (original skill) and run 2 (improved skill).</p>'
    + `<ul>${items}</ul>`
    + '<p>New to evals? Each report has a <a href="trial-1/#guide">Guide</a> tab that explains what an eval is, how skill-eval works and how to read the report.</p>'
    + '<p><a href="../">Back to the overview</a></p>';
}

export function checkPage(html) {
  const problems = [];
  if (/<script\b[^>]*\bsrc\s*=/i.test(html)) problems.push('external <script src>');
  if (/<link\b[^>]*\bhref\s*=/i.test(html)) problems.push('external <link href>');
  if (/@import\b/i.test(html)) problems.push('CSS @import');
  if (/\/Users\/(?!Shared\/)[^/\s"'<]+\//.test(html)) problems.push('local user path');
  return problems;
}

const readJson = (file) => JSON.parse(readFileSync(file, 'utf8'));

function iterationBenchmarks(resultsDir) {
  return readdirSync(resultsDir)
    .map((name) => ({ name, n: Number(/^iteration-(\d+)$/.exec(name)?.[1]) }))
    .filter(({ n }) => Number.isInteger(n))
    .sort((a, b) => a.n - b.n)
    .map(({ name }) => join(resultsDir, name, 'benchmark.json'))
    .filter(existsSync)
    .map(readJson);
}

function readTrials(dir) {
  return readdirSync(dir)
    .map((name) => ({ name, n: Number(/^trial-(\d+)$/.exec(name)?.[1]) }))
    .filter(({ n }) => Number.isInteger(n) && existsSync(join(dir, `trial-${n}`, 'iteration-1', 'benchmark.json')))
    .sort((a, b) => a.n - b.n)
    .map(({ name, n }) => {
      const improvedPath = join(dir, name, 'iteration-2', 'benchmark.json');
      return {
        trial: n,
        benchmark: readJson(join(dir, name, 'iteration-1', 'benchmark.json')),
        improved: existsSync(improvedPath) ? readJson(improvedPath) : undefined,
      };
    });
}

function triggerResults(dir) {
  if (!dir || !existsSync(dir)) return [];
  return readdirSync(dir).filter((f) => /^triggers-.*\.json$/.test(f)).sort().map((f) => readJson(join(dir, f)));
}

function main() {
  const { values: o } = parseArgs({
    options: Object.fromEntries(
      ['summary', 'item-id', 'costs', 'findings', 'usage', 'results-dir', 'report', 'screenshots', 'hub-config', 'triggers', 'trials-dir', 'font-dir', 'out']
        .map((k) => [k, k === 'report' ? { type: 'string', multiple: true } : { type: 'string' }]).concat([['check', { type: 'boolean' }]]),
    ),
  });
  for (const k of ['summary', 'item-id', 'costs', 'findings', 'usage', 'results-dir', 'out']) {
    if (!o[k]) throw new Error(`--${k} is required`);
  }
  const summary = readJson(o.summary);
  const item = summary.items?.[o['item-id']];
  if (!item) throw new Error(`no item ${o['item-id']} in ${o.summary}`);
  const data = {
    itemId: o['item-id'],
    item,
    costs: readJson(o.costs),
    findings: readJson(o.findings),
    roleShares: roleShares(readJson(o.usage)),
    cases: perCaseTable(iterationBenchmarks(o['results-dir'])),
    triggers: triggerResults(o.triggers ?? o['results-dir']),
    trials: o['trials-dir'] ? trialSpread(readTrials(o['trials-dir'])) : null,
    casesAcross: o['trials-dir'] ? perCaseAcrossTrials(readTrials(o['trials-dir']).map((t) => ({ trial: t.trial, original: t.benchmark, improved: t.improved }))) : [],
    reports: (o.report ?? []).map((_, i) => `report/trial-${i + 1}/`),
    hasHubConfig: Boolean(o['hub-config']),
    screenshots: o.screenshots && existsSync(o.screenshots)
      ? readdirSync(o.screenshots).filter((f) => f.endsWith('.png')).sort() : [],
  };
  const here = dirname(fileURLToPath(import.meta.url));
  const template = readFileSync(join(here, 'index.template.html'), 'utf8');
  const html = embedFonts(template, o['font-dir']).replace('__PAGE_DATA__', embedJson(data));
  mkdirSync(o.out, { recursive: true });
  writeFileSync(join(o.out, 'index.html'), html);
  (o.report ?? []).forEach((file, i) => {
    mkdirSync(join(o.out, 'report', `trial-${i + 1}`), { recursive: true });
    cpSync(file, join(o.out, 'report', `trial-${i + 1}`, 'index.html'));
  });
  if ((o.report ?? []).length) {
    writeFileSync(join(o.out, 'report', 'index.html'), reportIndexHtml(o.report.length));
  }
  if (data.screenshots.length) cpSync(o.screenshots, join(o.out, 'screenshots'), { recursive: true });
  if (o['hub-config']) cpSync(o['hub-config'], join(o.out, 'hub-config.yml'));
  if (o.check) {
    const problems = checkPage(html);
    if (problems.length) { console.error(`check failed: ${problems.join('; ')}`); process.exit(1); }
  }
  console.log(`wrote ${join(o.out, 'index.html')} (${data.cases.length} cases, ${data.costs.length} cost rows)`);
}

if (process.argv[1] === fileURLToPath(import.meta.url)) main();
