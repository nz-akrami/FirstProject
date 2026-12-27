import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import app


class TaskStorageTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test_tasks.db"
        self.db_patch = patch.object(app, "DB_PATH", self.db_path)
        self.db_patch.start()
        app.clear_cache()
        app.initialize_database()

    def tearDown(self):
        app.clear_cache()
        self.db_patch.stop()
        self.temp_dir.cleanup()

    def test_added_task_is_saved(self):
        task = app.add_task("Study Python")
        app.clear_cache()
        self.assertEqual(app.get_task(task["id"])["title"], "Study Python")

    def test_read_task_is_cached(self):
        task = app.add_task("Read chapter")
        app.clear_cache()
        loaded = app.get_task(task["id"])
        self.assertIn(task["id"], app.task_cache)
        self.assertEqual(loaded["title"], "Read chapter")

    def test_mark_done_updates_database_and_cache(self):
        task = app.add_task("Complete project")
        self.assertTrue(app.mark_task_done(task["id"]))
        self.assertNotIn(task["id"], app.task_cache)
        self.assertTrue(app.get_task(task["id"])["done"])

    def test_delete_removes_task_and_cache(self):
        task = app.add_task("Temporary task")
        self.assertTrue(app.delete_task(task["id"]))
        self.assertIsNone(app.get_task(task["id"]))
        self.assertNotIn(task["id"], app.task_cache)

    def test_empty_title_is_rejected(self):
        with self.assertRaises(ValueError):
            app.add_task("   ")


if __name__ == "__main__":
    unittest.main()
