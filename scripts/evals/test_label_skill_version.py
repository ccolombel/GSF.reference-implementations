"""Tests for label_skill_version.py."""
import json
import tempfile
import unittest
from pathlib import Path

import label_skill_version


class LabelSkillVersionTest(unittest.TestCase):
    def make_iteration(self, benchmark_meta, config):
        d = Path(tempfile.mkdtemp()) / "iteration-1"
        d.mkdir()
        (d / "benchmark.json").write_text(json.dumps({"metadata": benchmark_meta, "runs": [{"x": 1}]}))
        (d / "iteration_config.json").write_text(json.dumps(config))
        return d

    def test_writes_the_version_into_benchmark_metadata_and_iteration_config(self):
        d = self.make_iteration({"skill_name": "s", "iteration": 1}, {"iteration": 1, "mode": "baseline"})
        label_skill_version.label(d, "0.1.0")
        bench = json.loads((d / "benchmark.json").read_text())
        config = json.loads((d / "iteration_config.json").read_text())
        self.assertEqual(bench["metadata"]["skill_version"], "0.1.0")
        self.assertEqual(config["skill_version"], "0.1.0")
        self.assertEqual(bench["runs"], [{"x": 1}])
        self.assertEqual(config["mode"], "baseline")

    def test_refuses_to_overwrite_a_different_existing_version(self):
        d = self.make_iteration({"skill_version": "1.0.0"}, {"skill_version": "1.0.0"})
        with self.assertRaises(ValueError):
            label_skill_version.label(d, "0.1.0")

    def test_is_idempotent_for_the_same_version(self):
        d = self.make_iteration({"skill_version": "0.1.0"}, {"skill_version": "0.1.0"})
        label_skill_version.label(d, "0.1.0")
        self.assertEqual(json.loads((d / "benchmark.json").read_text())["metadata"]["skill_version"], "0.1.0")


if __name__ == "__main__":
    unittest.main()
