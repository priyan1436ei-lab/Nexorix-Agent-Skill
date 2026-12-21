import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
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

    def test_memory_connections_close_after_success(self):
        with tempfile.TemporaryDirectory() as root:
            db = Path(root) / "memory.db"
            connections = []
            connect = sqlite3.connect

            def track_connection(*args, **kwargs):
                conn = connect(*args, **kwargs)
                connections.append(conn)
                return conn

            try:
                with patch("local_runtime.sqlite3.connect", side_effect=track_connection):
                    self.assertIsNone(recall(db, "key"))
                    remember(db, "key", "first")
                    remember(db, "key", "updated")
                    self.assertEqual(recall(db, "key"), "updated")
                self.assertEqual(len(connections), 4)
                for conn in connections:
                    with self.assertRaises(sqlite3.ProgrammingError):
                        conn.execute("SELECT 1")
            finally:
                for conn in connections:
                    conn.close()

    def test_memory_connections_close_after_error(self):
        with tempfile.TemporaryDirectory() as root:
            db = Path(root) / "memory.db"
            remember(db, "key", "original")
            conn = sqlite3.connect(db)
            try:
                with patch("local_runtime.sqlite3.connect", return_value=conn):
                    with self.assertRaises(sqlite3.ProgrammingError):
                        remember(db, "key", object())
                with self.assertRaises(sqlite3.ProgrammingError):
                    conn.execute("SELECT 1")
            finally:
                conn.close()
            self.assertEqual(recall(db, "key"), "original")
