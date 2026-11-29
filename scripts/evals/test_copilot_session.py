"""Tests for copilot_session.py (find the session a prompt-mode run created)."""
import json
import tempfile
import unittest
from pathlib import Path

import copilot_session


def make_session(home, session_id, prompt):
    folder = home / "session-state" / session_id
    folder.mkdir(parents=True)
    events = [{"type": "session.start", "data": {"sessionId": session_id}},
              {"type": "user.message", "data": {"content": prompt}}]
    (folder / "events.jsonl").write_text("\n".join(json.dumps(e) for e in events) + "\n")


class FindSessionTest(unittest.TestCase):
    def setUp(self):
        self.home = Path(tempfile.mkdtemp())

    def test_returns_the_new_session_whose_first_message_is_the_prompt(self):
        make_session(self.home, "old", "Use skill-eval-runner on x")
        before = copilot_session.snapshot(self.home)
        make_session(self.home, "sub", "a sub-agent task")
        make_session(self.home, "main", "Use skill-eval-runner on x")
        self.assertEqual(copilot_session.find_new_session(self.home, before, "Use skill-eval-runner on x"), "main")

    def test_fails_when_no_new_session_matches(self):
        before = copilot_session.snapshot(self.home)
        make_session(self.home, "other", "something else")
        with self.assertRaises(LookupError):
            copilot_session.find_new_session(self.home, before, "Use skill-eval-runner on x")

    def test_fails_when_two_new_sessions_match(self):
        before = copilot_session.snapshot(self.home)
        make_session(self.home, "a", "same prompt")
        make_session(self.home, "b", "same prompt")
        with self.assertRaises(LookupError):
            copilot_session.find_new_session(self.home, before, "same prompt")


if __name__ == "__main__":
    unittest.main()
