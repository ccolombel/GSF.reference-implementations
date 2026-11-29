#!/usr/bin/env bash
# Run skill-eval on green-code-skill with GitHub Copilot CLI, in a throwaway,
# isolated stage. Results are copied back to a workspace only on success.
#
# Usage: scripts/evals/run-skill-eval.sh --mode smoke|run [--eval-id N] [--dry-run]
#   --mode run    works on the persistent workspace ($RUNS/green-code-skill/workspace)
#   --mode smoke  works on a scratch copy of it ($RUNS/scratch-<ts>/workspace)
#
# Environment:
#   SKILL_EVAL    community-collections/skill-eval directory (required, clean git tree)
#   RUNS          working root (default /Users/Shared/gsf-evals)
#   MODEL         Copilot model (default gpt-6-luna)
#   EFFORT        reasoning effort (default medium)
#   COPILOT_HOME  isolated Copilot home (default $RUNS/copilot-home)
set -euo pipefail

SKILL=green-code-skill
REPO_ROOT=$(cd "$(dirname "$0")/../.." && pwd)
SCRIPTS=$REPO_ROOT/scripts/evals
: "${SKILL_EVAL:?set SKILL_EVAL to the community-collections/skill-eval directory}"
RUNS=${RUNS:-/Users/Shared/gsf-evals}
MODEL=${MODEL:-gpt-6-luna}
EFFORT=${EFFORT:-medium}
export COPILOT_HOME=${COPILOT_HOME:-$RUNS/copilot-home}
ALLOW_TOOLS='read, write, shell(cd:*), shell(mkdir:*), shell(ls:*), shell(cat:*), shell(echo:*), shell(cp:*), shell(mv:*), shell(test:*), shell(head:*), shell(tail:*), shell(wc:*), shell(find:*), shell(sort:*), shell(grep:*), shell(sed:*), shell(python:*), shell(python3:*), shell(git:*), shell(jq:*)'

MODE='' EVAL_ID='' DRY_RUN=0
while [ $# -gt 0 ]; do
  case $1 in
    --mode) MODE=$2; shift 2 ;;
    --eval-id) EVAL_ID=$2; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    *) echo "unknown argument: $1" >&2; exit 64 ;;
  esac
done
die() { echo "error: $*" >&2; exit 2; }
[ "$MODE" = smoke ] || [ "$MODE" = run ] || die "--mode smoke|run is required"
[ -f "$COPILOT_HOME/settings.json" ] || die "no isolated Copilot home at $COPILOT_HOME"

# 1. Pin and record versions.
[ -z "$(git -C "$SKILL_EVAL" status --porcelain)" ] || die "skill-eval checkout has local changes"
COPILOT_VERSION=$(copilot --version | head -1 | grep -oE '[0-9]+(\.[0-9]+)+' | head -1)
SKILL_EVAL_SHA=$(git -C "$SKILL_EVAL" rev-parse HEAD)
TS=$(date -u +%Y%m%dT%H%M%SZ)
PERSISTENT=$RUNS/$SKILL/workspace
mkdir -p "$PERSISTENT"
if [ "$MODE" = run ]; then
  WORKSPACE_SRC=$PERSISTENT
else
  WORKSPACE_SRC=$RUNS/scratch-$TS/workspace
  mkdir -p "$WORKSPACE_SRC"
  cp -R "$PERSISTENT"/. "$WORKSPACE_SRC"/
fi
PREV_META=$(find "$WORKSPACE_SRC" -maxdepth 2 -name run-meta.json -path '*iteration-*' | sort -V | tail -1)
if [ -n "$PREV_META" ]; then
  python3 - "$PREV_META" "$COPILOT_VERSION" "$SKILL_EVAL_SHA" "$MODEL" "$EFFORT" <<'PY' || die "pinned versions differ from the previous run (see above)"
import json, sys
meta = json.load(open(sys.argv[1]))
now = dict(zip(["copilotVersion", "skillEvalSha", "model", "effort"], sys.argv[2:]))
diff = {k: (meta.get(k), v) for k, v in now.items() if meta.get(k) != v}
for k, (old, new) in diff.items():
    print(f"  {k}: previous={old} now={new}", file=sys.stderr)
sys.exit(1 if diff else 0)
PY
fi

# 2. Build the stage.
STAGE=$RUNS/stage-$TS
mkdir -p "$STAGE/.github/skills" "$STAGE/.github/agents" "$STAGE/skills" "$STAGE/evals/skills/$SKILL"
cp -R "$SKILL_EVAL/skills/skill-eval-runner" "$SKILL_EVAL/skills/skill-eval-generator" "$STAGE/.github/skills/"
cp "$SKILL_EVAL"/agents/*.agent.md "$STAGE/.github/agents/"
cp -R "$REPO_ROOT/tools/gsf/$SKILL" "$STAGE/skills/$SKILL"
cp "$REPO_ROOT/evals/skills/$SKILL/evals.json" "$STAGE/evals/skills/$SKILL/"
cp -R "$REPO_ROOT/evals/skills/$SKILL/files" "$STAGE/evals/skills/$SKILL/"
printf 'evals/**/workspace/\n' > "$STAGE/.gitignore"
(cd "$STAGE" && git init -q && git add -A && git -c user.name=skill-eval -c user.email=skill-eval@localhost -c commit.gpgsign=false commit -qm stage)
mkdir -p "$STAGE/evals/skills/$SKILL/workspace"
cp -R "$WORKSPACE_SRC"/. "$STAGE/evals/skills/$SKILL/workspace/"

# 3. Check what Copilot will load from the stage.
cd "$STAGE"
copilot skill list --json > "$STAGE/skill-list.json"
copilot instruction list --json > "$STAGE/instruction-list.json"
python3 - "$STAGE" <<'PY' || die "unexpected skills or instructions would be loaded (see above)"
import json, sys
stage = sys.argv[1]
skills = json.load(open(f"{stage}/skill-list.json"))
names = sorted(s["name"] for s in skills if s.get("source") != "builtin" and s.get("enabled", True))
instructions = json.load(open(f"{stage}/instruction-list.json"))
print(f"  non-builtin skills: {names}")
print(f"  instruction sources: {len(instructions)}")
ok = names == ["skill-eval-generator", "skill-eval-runner"] and instructions == []
sys.exit(0 if ok else 1)
PY
FOUND=$(find "$STAGE" -name SKILL.md -path "*$SKILL*" | sed "s|^$STAGE/||")
[ "$FOUND" = "skills/$SKILL/SKILL.md" ] || die "skill found outside skills/: $FOUND"

PROMPT="Use skill-eval-runner on $SKILL with --repo-root . Run the evals only. Do not generate the final HTML report."
[ -n "$EVAL_ID" ] && PROMPT="$PROMPT Run only eval $EVAL_ID: pass --eval-id $EVAL_ID to prepare_workspace.py."
CMD=(copilot -p "$PROMPT" --trust-folder --no-auto-update
  --model "$MODEL" --reasoning-effort "$EFFORT" --allow-tool="$ALLOW_TOOLS"
  --log-dir "$STAGE/copilot-logs" --usage-output-file "$STAGE/copilot-usage.json"
  --no-ask-user)

if [ "$DRY_RUN" = 1 ]; then
  echo "stage: $STAGE"
  printf 'command:'; printf ' %q' "${CMD[@]}"; echo
  exit 0
fi

# 4. Run (90 minute limit). --trust-folder cannot be combined with --session-id,
#    so the new session is identified afterwards by its first message.
python3 "$SCRIPTS/copilot_session.py" snapshot "$COPILOT_HOME" > "$STAGE/sessions-before.txt"
STARTED=$(date -u +%Y-%m-%dT%H:%M:%SZ)
set +e
timeout 5400 "${CMD[@]}" </dev/null 2>&1 | tee "$STAGE/copilot.log"
STATUS=${PIPESTATUS[0]}
set -e
# 5. Never copy a failed run back.
if [ "$STATUS" != 0 ]; then
  echo "copilot exited with status $STATUS; nothing copied back. Stage kept at $STAGE" >&2
  exit 1
fi

# 6. Report, checks, metadata, copy back.
WS=evals/skills/$SKILL/workspace
SESSION_ID=$(python3 "$SCRIPTS/copilot_session.py" find "$COPILOT_HOME" "$STAGE/sessions-before.txt" "$PROMPT") \
  || die "could not identify the Copilot session; stage kept at $STAGE"
EVENTS=$COPILOT_HOME/session-state/$SESSION_ID/events.jsonl
python3 .github/skills/skill-eval-runner/eval-viewer/generate_review.py "$WS" --skill-name "$SKILL" \
  --usage-output-file "$STAGE/copilot-usage.json" --copilot-events-file "$EVENTS" --static "$WS/report.html"
ITERATION_DIR=$(find "$WS" -maxdepth 1 -type d -name 'iteration-*' | sort -V | tail -1)
CHECK=0
python3 "$SCRIPTS/check_run.py" "$EVENTS" "$ITERATION_DIR" --model "$MODEL" || CHECK=$?
python3 - "$ITERATION_DIR/run-meta.json" <<PY
import json, sys
json.dump({"copilotVersion": "$COPILOT_VERSION", "skillEvalSha": "$SKILL_EVAL_SHA", "model": "$MODEL",
           "effort": "$EFFORT", "startedAt": "$STARTED", "finishedAt": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
           "mode": "$MODE", "evalId": ${EVAL_ID:-None}}, open(sys.argv[1], "w"), indent=2)
PY
cp -R "$WS"/. "$WORKSPACE_SRC"/
python3 - "$ITERATION_DIR/usage_summary.json" <<'PY'
import json, sys
s = json.load(open(sys.argv[1])).get("session", {})
print(f"tokens: {s.get('total_tokens')} (of which cached input: {s.get('input_cached_tokens')}); "
      f"model API time: {s.get('total_api_duration_ms')} ms")
PY
echo "iteration: $(basename "$ITERATION_DIR") -> $WORKSPACE_SRC"
grep -iE 'credit|premium|usage' "$STAGE/copilot.log" | tail -3 || true
[ "$CHECK" = 0 ] || { echo "post-run checks FAILED: do not publish this iteration" >&2; exit 3; }
