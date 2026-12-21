import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "nexorix-agent-skill" / "scripts"))
from local_runtime import safe_path, remember, recall

class RuntimeTests(unittest.TestCase):
    def test_workspace(self):
        with tempfile.TemporaryDirectory() as root:
            self.assertEqual(safe_path(root, "a"), Path(root).resolve() / "a")
            with self.assertRaises(ValueError):
                safe_path(root, "../outside")
    def test_memory(self):
        with tempfile.TemporaryDirectory() as root:
            db = Path(root) / "memory.db"
            self.assertIsNone(recall(db, "key"))
            remember(db, "key", "value")
            self.assertEqual(recall(db, "key"), "value")
