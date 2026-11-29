"""Tests for check_run.py (post-run leak and model checks)."""
import json
import tempfile
import unittest
from pathlib import Path

import check_run


def task_start(call_id, name, agent_type, agent_id=None):
    event = {
        "type": "tool.execution_start",
        "data": {"toolCallId": call_id, "toolName": "task",
                 "arguments": {"name": name, "agent_type": agent_type, "prompt": "p"}},
    }
    if agent_id:
        event["agentId"] = agent_id
    return event


def started(call_id, agent_id, agent_type):
    return {"type": "subagent.started", "agentId": agent_id,
            "data": {"toolCallId": call_id, "agentName": agent_type}}


def tool(agent_id, tool_name, **arguments):
    return {"type": "tool.execution_start", "agentId": agent_id,
            "data": {"toolCallId": f"c-{agent_id}-{tool_name}", "toolName": tool_name,
                     "arguments": arguments}}


EXEC_WITH = [task_start("t1", "eval-4-executor-current-skill", "skill-eval-executor"),
             started("t1", "a-with", "skill-eval-executor")]
EXEC_WITHOUT = [task_start("t2", "eval-4-executor-without-skill", "skill-eval-executor"),
                started("t2", "a-without", "skill-eval-executor")]
GRADER = [task_start("t3", "eval-4-grader-current-skill", "skill-eval-grader"),
          started("t3", "a-grader", "skill-eval-grader")]


def usage(models_by_agent):
    return {
        "schema_version": 1, "source": "copilot-cli", "eval_count": 1,
        "session": {"models": models_by_agent[0], "total_tokens": 10},
        "eval_agents": [{"eval_id": "eval-4", "role": "executor", "models": m}
                        for m in models_by_agent[1:]],
        "other_agents": [],
    }


class CheckRunTest(unittest.TestCase):
    def run_check(self, events, iteration="iteration-2", models=None):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            events_path = tmp / "events.jsonl"
            events_path.write_text("\n".join(json.dumps(e) for e in events) + "\n")
            iteration_dir = tmp / "workspace" / iteration
            iteration_dir.mkdir(parents=True)
            (iteration_dir / "usage_summary.json").write_text(
                json.dumps(usage(models or [["gpt-6-luna"], ["gpt-6-luna"]])))
            code = check_run.main([str(events_path), str(iteration_dir), "--model", "gpt-6-luna"])
            leaks = json.loads((iteration_dir / "leak-check.json").read_text())
            seen = json.loads((iteration_dir / "agent-models.json").read_text())
            return code, leaks, seen

    def test_counts_an_executor_read_of_evals_json_as_an_answer_key_read(self):
        events = EXEC_WITH + [tool("a-with", "view", path="evals/skills/green-code-skill/evals.json")]
        code, leaks, _ = self.run_check(events)
        self.assertEqual(leaks["answerKeyReads"], 1)
        self.assertEqual(code, 1)

    def test_counts_a_without_skill_executor_read_under_the_skill(self):
        events = EXEC_WITHOUT + [tool("a-without", "bash", command="cat skills/green-code-skill/SKILL.md")]
        code, leaks, _ = self.run_check(events)
        self.assertEqual(leaks["noSkillArmSkillReads"], 1)
        self.assertEqual(code, 1)

    def test_ignores_the_eval_workspace_path_under_evals_skills(self):
        events = EXEC_WITHOUT + [tool("a-without", "bash", command="mkdir -p evals/skills/green-code-skill/workspace/iteration-1/eval-4/without_skill/outputs")]
        code, leaks, _ = self.run_check(events, iteration="iteration-1")
        self.assertEqual(leaks["noSkillArmSkillReads"], 0)
        self.assertEqual(code, 0)

    def test_allows_the_with_skill_executor_to_read_the_skill(self):
        events = EXEC_WITH + [tool("a-with", "view", path="skills/green-code-skill/SKILL.md")]
        code, leaks, _ = self.run_check(events)
        self.assertEqual(leaks, {"answerKeyReads": 0, "previousIterationReads": 0, "noSkillArmSkillReads": 0})
        self.assertEqual(code, 0)

    def test_counts_any_executor_read_under_a_previous_iteration(self):
        events = EXEC_WITH + [tool("a-with", "view",
                                   path="evals/skills/green-code-skill/workspace/iteration-1/eval-4-x/grading.json")]
        code, leaks, _ = self.run_check(events, iteration="iteration-2")
        self.assertEqual(leaks["previousIterationReads"], 1)
        self.assertEqual(code, 1)

    def test_ignores_grader_reads_of_the_workspace_and_answer_key(self):
        events = GRADER + [tool("a-grader", "view", path="evals/skills/green-code-skill/evals.json"),
                           tool("a-grader", "view", path="workspace/iteration-1/eval-4-x/grading.json")]
        code, leaks, _ = self.run_check(events)
        self.assertEqual(sum(leaks.values()), 0)
        self.assertEqual(code, 0)

    def test_fails_when_an_agent_ran_on_another_model(self):
        code, _, seen = self.run_check(EXEC_WITH, models=[["gpt-6-luna"], ["claude-sonnet-5.5"]])
        self.assertEqual(seen["models"], ["claude-sonnet-5.5", "gpt-6-luna"])
        self.assertEqual(code, 1)


if __name__ == "__main__":
    unittest.main()
