"""The database of the ERD (Lab 2): only the tables that UC1 Submit Ticket touches."""
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS employees (
    id         INTEGER PRIMARY KEY,
    name       TEXT NOT NULL,
    email      TEXT NOT NULL UNIQUE,
    department TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS support_engineers (
    id    INTEGER PRIMARY KEY,
    name  TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS categories (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS engineer_categories (
    engineer_id INTEGER NOT NULL REFERENCES support_engineers (id),
    category_id INTEGER NOT NULL REFERENCES categories (id),
    PRIMARY KEY (engineer_id, category_id)
);
CREATE TABLE IF NOT EXISTS equipment (
    id               INTEGER PRIMARY KEY,
    employee_id      INTEGER REFERENCES employees (id),
    inventory_number TEXT NOT NULL UNIQUE,
    model            TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS tickets (
    id           INTEGER PRIMARY KEY,
    employee_id  INTEGER NOT NULL REFERENCES employees (id),
    engineer_id  INTEGER REFERENCES support_engineers (id),
    category_id  INTEGER NOT NULL REFERENCES categories (id),
    equipment_id INTEGER REFERENCES equipment (id),
    title        TEXT NOT NULL,
    description  TEXT NOT NULL,
    priority     TEXT NOT NULL CHECK (priority IN ('Low', 'Medium', 'High')),
    created_at   TEXT NOT NULL,
    resolution   TEXT,
    status       TEXT NOT NULL CHECK (status IN ('New', 'InProgress', 'Resolved', 'Closed', 'Cancelled')),
    CHECK (status NOT IN ('InProgress', 'Resolved', 'Closed') OR engineer_id IS NOT NULL)
);
-- BR-1: at most one open ticket per piece of equipment
CREATE UNIQUE INDEX IF NOT EXISTS one_open_ticket_per_equipment
    ON tickets (equipment_id) WHERE status IN ('New', 'InProgress', 'Resolved');
CREATE TABLE IF NOT EXISTS outbox (
    id         INTEGER PRIMARY KEY,
    recipient  TEXT NOT NULL,
    subject    TEXT NOT NULL,
    created_at TEXT NOT NULL,
    sent_at    TEXT
);
"""

DEMO_DATA = """
INSERT OR IGNORE INTO employees VALUES
    (1, 'Demo Employee One', 'employee1@example.com', 'Accounting'),
    (2, 'Demo Employee Two', 'employee2@example.com', 'Sales');
INSERT OR IGNORE INTO support_engineers VALUES
    (1, 'Demo Engineer One', 'engineer1@example.com'),
    (2, 'Demo Engineer Two', 'engineer2@example.com');
INSERT OR IGNORE INTO categories VALUES (1, 'Hardware'), (2, 'Software'), (3, 'Network'), (4, 'Access');
INSERT OR IGNORE INTO engineer_categories VALUES (1, 1), (1, 3), (2, 2), (2, 4), (2, 1);
INSERT OR IGNORE INTO equipment VALUES
    (1, 1, 'PC-001', 'Laptop'),
    (2, 2, 'PC-002', 'Desktop'),
    (3, 1, 'PR-001', 'Printer');
"""


def connect(path="helpdesk.db"):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")  # SQLite checks foreign keys only when asked
    db.executescript(SCHEMA)
    db.executescript(DEMO_DATA)
    db.commit()
    return db
