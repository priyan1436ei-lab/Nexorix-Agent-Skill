import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "nexorix-agent-skill" / "scripts"))
from check_plan import validate

class PlanTests(unittest.TestCase):
    def test_read(self):
        self.assertEqual(validate({"steps":[{"tool":"read_file"}]})[0]["status"], "preflight-only")
    def test_review(self):
        self.assertEqual(validate({"steps":[{"tool":"delete_file","approved":True}]})[0]["status"], "review-required")
    def test_unknown(self):
        self.assertEqual(validate({"steps":[{"tool":"unknown"}]})[0]["status"], "blocked")
    def test_empty(self):
        with self.assertRaises(ValueError):
            validate({"steps":[]})
    def test_invalid(self):
        with self.assertRaises(ValueError):
            validate({"steps":[None]})

if __name__ == "__main__":
    unittest.main()
