import tempfile
import unittest
from pathlib import Path
from memory import PreferenceMemory

class MemoryTests(unittest.TestCase):
    def test_preferences_persist(self):
        with tempfile.TemporaryDirectory() as d:
            db = PreferenceMemory(Path(d) / "test.sqlite")
            db.remember_category("u1", "technology")
            self.assertEqual(db.get_categories("u1"), ["technology"])
            db2 = PreferenceMemory(Path(d) / "test.sqlite")
            self.assertEqual(db2.get_categories("u1"), ["technology"])

    def test_users_are_isolated(self):
        with tempfile.TemporaryDirectory() as d:
            db = PreferenceMemory(Path(d) / "test.sqlite")
            db.remember_category("u1", "sports")
            self.assertEqual(db.get_categories("u2"), [])

    def test_turn_history(self):
        with tempfile.TemporaryDirectory() as d:
            db = PreferenceMemory(Path(d) / "test.sqlite")
            db.save_turn("u1", "user", "I like music")
            self.assertEqual(db.recent_turns("u1")[0]["content"], "I like music")

if __name__ == "__main__":
    unittest.main()
