"""Tests for run_trigger_check.py case building and competitor handling."""
import tempfile
import unittest
from pathlib import Path

import run_trigger_check


class BuildCasesTest(unittest.TestCase):
    def test_hard_set_repeats_each_prompt_once_per_trial(self):
        cases = run_trigger_check.build_cases("hard", trials=3)
        self.assertEqual(len(cases), 36)
        self.assertEqual({c["trial"] for c in cases}, {1, 2, 3})
        self.assertEqual(sum(1 for c in cases if c["should_trigger"]), 18)
        self.assertTrue(all(c["source"] == "triggers-hard" and c["id"].startswith("h") for c in cases))

    def test_standard_set_keeps_the_original_eleven_prompts_once(self):
        cases = run_trigger_check.build_cases("standard", trials=1)
        self.assertEqual(len(cases), 11)
        self.assertEqual(sum(1 for c in cases if c["should_trigger"]), 7)


class CompetitorTest(unittest.TestCase):
    def test_reads_competitor_skill_names_from_their_frontmatter(self):
        d = Path(tempfile.mkdtemp()) / "some-folder"
        d.mkdir()
        (d / "SKILL.md").write_text("---\nname: foursight-code-review\ndescription: x\n---\nbody\n")
        self.assertEqual(run_trigger_check.skill_name(d), "foursight-code-review")

    def test_expected_project_skills_include_target_and_competitors(self):
        self.assertEqual(run_trigger_check.expected_project_skills("green-code-skill", ["b-skill", "a-skill"]),
                         ["a-skill", "b-skill", "green-code-skill"])


if __name__ == "__main__":
    unittest.main()
