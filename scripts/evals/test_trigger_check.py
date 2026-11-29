"""Tests for trigger_check.py (was the skill loaded in a Copilot session?)."""
import json
import tempfile
import unittest
from pathlib import Path

import trigger_check


def write_events(events):
    tmp = tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False)
    tmp.write("\n".join(json.dumps(e) for e in events) + "\n")
    tmp.close()
    return Path(tmp.name)


class TriggerCheckTest(unittest.TestCase):
    def test_detects_a_skill_invoked_event_for_the_target_skill(self):
        path = write_events([{"type": "skill.invoked", "data": {"name": "green-code-skill", "source": "project"}}])
        self.assertTrue(trigger_check.skill_loaded(path, "green-code-skill"))

    def test_detects_a_skill_tool_call_for_the_target_skill(self):
        path = write_events([{"type": "tool.execution_start",
                              "data": {"toolName": "skill", "arguments": {"skill": "green-code-skill"}}}])
        self.assertTrue(trigger_check.skill_loaded(path, "green-code-skill"))

    def test_ignores_loads_of_other_skills(self):
        path = write_events([{"type": "skill.invoked", "data": {"name": "pr-stack"}},
                             {"type": "tool.execution_start",
                              "data": {"toolName": "skill", "arguments": {"skill": "github-pr-media"}}}])
        self.assertFalse(trigger_check.skill_loaded(path, "green-code-skill"))

    def test_ignores_a_plain_read_of_skill_md_by_path(self):
        path = write_events([{"type": "tool.execution_start",
                              "data": {"toolName": "view",
                                       "arguments": {"path": ".github/skills/green-code-skill/SKILL.md"}}}])
        self.assertFalse(trigger_check.skill_loaded(path, "green-code-skill"))

    def test_summarize_counts_expected_and_observed(self):
        cases = [
            {"source": "evals", "id": 1, "should_trigger": True, "triggered": True},
            {"source": "evals", "id": 8, "should_trigger": False, "triggered": True},
            {"source": "triggers", "id": None, "should_trigger": False, "triggered": False},
        ]
        summary = trigger_check.summarize(cases)
        self.assertEqual(summary["shouldTrigger"], {"total": 1, "triggered": 1})
        self.assertEqual(summary["shouldNotTrigger"], {"total": 2, "triggered": 1})


if __name__ == "__main__":
    unittest.main()
