import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import db as database  # noqa: E402
import tickets  # noqa: E402


class SubmitTicketTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.path = str(Path(self.folder.name) / "test.db")
        self.db = database.connect(self.path)

    def tearDown(self):
        self.db.close()
        self.folder.cleanup()

    def count(self, table):
        return self.db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]

    def submit(self, **changes):
        data = dict(employee_id=1, category_id=1, title="Laptop does not start",
                    description="Black screen", equipment_id=1)
        data.update(changes)
        return tickets.submit(self.db, **data)

    def test_success_is_stored_after_restart(self):
        ticket = self.submit()
        self.assertEqual(ticket["status"], "New")
        self.assertEqual(self.count("outbox"), 2)  # two engineers of Hardware
        self.db.close()
        self.db = database.connect(self.path)
        self.assertEqual(tickets.get(self.db, ticket["id"]), ticket)

    def test_extensions_store_nothing(self):
        for error, changes in [(tickets.Invalid, {"title": "  "}), (tickets.Invalid, {"category_id": 99}),
                               (tickets.Forbidden, {"equipment_id": 2})]:
            with self.assertRaises(error):
                self.submit(**changes)
        self.assertEqual(self.count("tickets"), 0)
        self.assertEqual(self.count("outbox"), 0)

    def test_second_open_ticket_for_equipment(self):
        first = self.submit()
        with self.assertRaises(tickets.Conflict) as caught:
            self.submit()
        self.assertEqual(caught.exception.existing, first)
        self.assertEqual(self.count("tickets"), 1)


if __name__ == "__main__":
    unittest.main()
