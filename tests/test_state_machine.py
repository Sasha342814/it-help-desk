import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import tickets  # noqa: E402

STATES = ["New", "InProgress", "Resolved", "Closed", "Cancelled"]
EVENTS = ["take", "resolve", "cancel", "confirm", "reopen", "expire"]


class StateMachineTest(unittest.TestCase):
    def test_every_transition_of_the_diagram(self):
        for state, event, result in [
            ("New", "take", "InProgress"), ("New", "cancel", "Cancelled"),
            ("InProgress", "resolve", "Resolved"), ("InProgress", "cancel", "Cancelled"),
            ("Resolved", "confirm", "Closed"), ("Resolved", "reopen", "InProgress"),
            ("Resolved", "expire", "Closed"),
        ]:
            self.assertEqual(tickets.next_state(state, event), result)

    def test_ignored_events_change_nothing(self):
        self.assertEqual(tickets.next_state("Closed", "confirm"), "Closed")
        self.assertEqual(tickets.next_state("Cancelled", "cancel"), "Cancelled")

    def test_every_other_pair_is_rejected(self):
        self.assertEqual(len(tickets.TRANSITIONS), 9)
        for state in STATES:
            for event in EVENTS:
                if (state, event) not in tickets.TRANSITIONS:
                    with self.assertRaises(tickets.NotAllowed, msg=f"{state} x {event}"):
                        tickets.next_state(state, event)


if __name__ == "__main__":
    unittest.main()
