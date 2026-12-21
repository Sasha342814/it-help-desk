"""Business rules of tickets. Knows nothing about HTTP."""
import sqlite3
from datetime import datetime, timezone

# The state machine of Lab 3: (state, event) -> next state
TRANSITIONS = {
    ("New", "take"): "InProgress",
    ("New", "cancel"): "Cancelled",
    ("InProgress", "resolve"): "Resolved",
    ("InProgress", "cancel"): "Cancelled",      # finding F2
    ("Resolved", "confirm"): "Closed",
    ("Resolved", "reopen"): "InProgress",       # finding F3
    ("Resolved", "expire"): "Closed",           # after(3 days)
    ("Closed", "confirm"): "Closed",            # ignore
    ("Cancelled", "cancel"): "Cancelled",       # ignore
}
PRIORITIES = ("Low", "Medium", "High")


class Refused(Exception):
    """An extension of a use case: an expected situation, not a crash."""

    def __init__(self, message, existing=None):
        super().__init__(message)
        self.existing = existing


class Invalid(Refused):
    """Extension 4a."""


class Forbidden(Refused):
    """Extension 4b."""


class Conflict(Refused):
    """Extension 4c."""


class NotFound(Refused):
    """No such employee or ticket."""


class NotAllowed(Refused):
    """The event is not allowed in this state."""


def next_state(state, event):
    """The only place that decides whether an event is allowed in a state."""
    if (state, event) not in TRANSITIONS:
        raise NotAllowed(f"'{event}' is not allowed when the ticket is {state}")
    return TRANSITIONS[(state, event)]


def get(db, ticket_id):
    row = db.execute("SELECT * FROM tickets WHERE id = ?", (ticket_id,)).fetchone()
    if row is None:
        raise NotFound("no such ticket")
    return {
        "id": row["id"], "employeeId": row["employee_id"], "engineerId": row["engineer_id"],
        "categoryId": row["category_id"], "equipmentId": row["equipment_id"], "title": row["title"],
        "description": row["description"], "priority": row["priority"], "createdAt": row["created_at"],
        "resolution": row["resolution"], "status": row["status"],
    }


def _open_ticket(db, equipment_id):
    row = db.execute("SELECT id FROM tickets WHERE equipment_id = ?"
                     " AND status IN ('New', 'InProgress', 'Resolved')", (equipment_id,)).fetchone()
    return get(db, row["id"]) if row else None


def _is_id(value):
    return type(value) is int and 0 < value < 2 ** 63


def submit(db, employee_id, category_id, title, description, priority="Medium", equipment_id=None, now=None):
    """UC1 Submit Ticket, steps 4 to 6 of the main success scenario."""
    now = (now or datetime.now(timezone.utc)).isoformat()
    # step 4 / extension 4a: the data is complete and correct
    if not isinstance(title, str) or not title.strip():
        raise Invalid("the title is empty")
    if not isinstance(description, str) or not description.strip():
        raise Invalid("the description is empty")
    if priority not in PRIORITIES:
        raise Invalid("the priority must be Low, Medium or High")
    if not _is_id(employee_id):
        raise NotFound("no such employee")
    if not _is_id(category_id):
        raise Invalid("no such category")
    if equipment_id is not None and not _is_id(equipment_id):
        raise Invalid("equipmentId must be a positive number")

    with db:  # one transaction: the ticket and the e-mails are saved together (ADR-001)
        if db.execute("SELECT 1 FROM employees WHERE id = ?", (employee_id,)).fetchone() is None:
            raise NotFound("no such employee")
        if db.execute("SELECT 1 FROM categories WHERE id = ?", (category_id,)).fetchone() is None:
            raise Invalid("no such category")
        if equipment_id is not None:
            item = db.execute("SELECT employee_id FROM equipment WHERE id = ?", (equipment_id,)).fetchone()
            if item is None or item["employee_id"] != employee_id:  # extension 4b
                raise Forbidden("this equipment is not assigned to the employee")
            existing = _open_ticket(db, equipment_id)
            if existing:                                             # extension 4c
                raise Conflict("this equipment already has an open ticket", existing)
        try:
            cursor = db.execute(                                     # step 5
                "INSERT INTO tickets (employee_id, category_id, equipment_id, title, description,"
                " priority, created_at, status) VALUES (?, ?, ?, ?, ?, ?, ?, 'New')",
                (employee_id, category_id, equipment_id, title.strip(), description.strip(), priority, now))
        except sqlite3.IntegrityError:  # two requests at the same moment: the unique index decides
            raise Conflict("this equipment already has an open ticket",
                           _open_ticket(db, equipment_id)) from None
        # step 6 / extension 6a: the e-mails wait in the outbox
        engineers = db.execute(
            "SELECT e.email FROM support_engineers e JOIN engineer_categories c ON c.engineer_id = e.id"
            " WHERE c.category_id = ?", (category_id,)).fetchall()
        for engineer in engineers:
            db.execute("INSERT INTO outbox (recipient, subject, created_at) VALUES (?, ?, ?)",
                       (engineer["email"], f"New ticket #{cursor.lastrowid}: {title.strip()}", now))
    return get(db, cursor.lastrowid)  # step 7
