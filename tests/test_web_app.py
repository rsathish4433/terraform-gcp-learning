import sqlite3
import tempfile
import unittest
from pathlib import Path

from web_app import create_app


class WebAppTestCase(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "tracker.db"
        self.app = create_app(
            {
                "TESTING": True,
                "DATABASE": str(self.db_path),
                "SECRET_KEY": "test-key",
            }
        )
        self.client = self.app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def table_count(self, table):
        with sqlite3.connect(self.db_path) as connection:
            return connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]

    def test_home_page_uses_generic_title_and_all_forms(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Learning Journey Tracker", response.data)
        for value in (b"daily", b"exercise", b"resource", b"note", b"commit"):
            self.assertIn(f'name="entry_type" value="{value.decode()}"'.encode(), response.data)

    def test_each_entry_type_is_saved_to_shared_database(self):
        entries = [
            (
                "/entries",
                {
                    "entry_type": "daily",
                    "day_number": "2",
                    "topic": "Python",
                    "status": "completed",
                    "time_spent": "45",
                },
                "daily_progress",
            ),
            (
                "/entries",
                {
                    "entry_type": "exercise",
                    "day_number": "2",
                    "exercise_name": "Build form",
                    "status": "completed",
                },
                "exercises",
            ),
            (
                "/entries",
                {
                    "entry_type": "resource",
                    "day_number": "2",
                    "resource_type": "database",
                    "resource_name": "learning-db",
                },
                "gcp_resources",
            ),
            (
                "/entries",
                {
                    "entry_type": "note",
                    "day_number": "2",
                    "topic": "Forms",
                    "note": "Validate user input.",
                    "importance": "high",
                },
                "learning_notes",
            ),
            (
                "/entries",
                {
                    "entry_type": "commit",
                    "day_number": "2",
                    "commit_hash": "abc123",
                    "commit_message": "Add web form",
                },
                "github_commits",
            ),
        ]

        for url, data, table in entries:
            with self.subTest(entry_type=data["entry_type"]):
                response = self.client.post(url, data=data)
                self.assertEqual(response.status_code, 302)
                self.assertEqual(self.table_count(table), 1)

    def test_invalid_input_does_not_write_and_is_reported(self):
        response = self.client.post(
            "/entries",
            data={
                "entry_type": "daily",
                "day_number": "not-a-number",
                "topic": "Python",
                "status": "completed",
            },
            follow_redirects=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Day number must be a number.", response.data)
        self.assertEqual(self.table_count("daily_progress"), 0)


if __name__ == "__main__":
    unittest.main()
