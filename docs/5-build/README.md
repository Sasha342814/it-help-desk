# Lab 5 — Build and check

## What was built

UC1 Submit Ticket, from an HTTP request `POST /tickets` through the business rules down to an SQLite database.

| File | What it is | Model it follows |
|---|---|---|
| `src/db.py` | the tables and demo data | ERD and mapping table (Lab 2) |
| `src/tickets.py` | business rules and the state machine | UC1 (Lab 1), state machine and state-event table (Lab 3) |
| `src/api.py` | the HTTP API | sequence diagram (Lab 3), container API (Lab 4) |
| `tests/test_state_machine.py` | the state machine, every pair of state and event | state-event table (Lab 3) |
| `tests/test_submit_ticket.py` | UC1: success, extensions, data after a restart | UC1 (Lab 1) |

## How to run it

Python 3.10 or newer; nothing else to install. The commands are for macOS and Linux; on Windows use `python` instead of
`python3` and run `curl` in Git Bash. Run them from the root of the repository.

```bash
python3 src/api.py
```

```bash
python3 -m unittest discover -s tests -v
```

A request that succeeds (in a second terminal, with a new database):

```bash
curl -X POST http://localhost:8000/tickets -H "Content-Type: application/json" -d '{"employeeId": 1, "categoryId": 1, "equipmentId": 1, "title": "Laptop does not start", "description": "Black screen", "priority": "High"}'
```

Answer `201 Created` (the time differs):

```json
{"id": 1, "employeeId": 1, "engineerId": null, "categoryId": 1, "equipmentId": 1,
 "title": "Laptop does not start", "description": "Black screen", "priority": "High",
 "createdAt": "2026-12-21T21:03:54+00:00", "resolution": null, "status": "New"}
```

A request that is refused (extension 4c), the same equipment again:

```bash
curl -X POST http://localhost:8000/tickets -H "Content-Type: application/json" -d '{"employeeId": 1, "categoryId": 1, "equipmentId": 1, "title": "Again", "description": "Still black"}'
```

Answer `409 Conflict`:

```json
{"error": "this equipment already has an open ticket",
 "existing": {"id": 1, "employeeId": 1, "engineerId": null, "categoryId": 1, "equipmentId": 1,
  "title": "Laptop does not start", "description": "Black screen", "priority": "High",
  "createdAt": "2026-12-21T21:03:54+00:00", "resolution": null, "status": "New"}}
```

After a restart of the program, `curl http://localhost:8000/tickets/1` still returns the ticket. To start with an empty
database, delete the file `helpdesk.db`.

## The state machine in the code

All transitions are decided in `src/tickets.py`, by `TRANSITIONS` and `next_state()`:

```python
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
```

## Code against the models

| # | In the models | In the code | Verdict | Decision |
|---|---|---|---|---|
| 1 | Lab 1: UC1, steps 4–6 and extensions 4a–4c | `submit()` makes the same checks and refuses with 400, 403, 409 | convergence | — |
| 2 | Lab 2: ERD, the tables UC1 touches, and BR-1 | `src/db.py`: the same names and keys, `CHECK` for enumerations, unique index `one_open_ticket_per_equipment` | convergence | — |
| 3 | Lab 3: state machine, 7 arrows between states and 2 "ignore" cells | `TRANSITIONS` has these 9 pairs | convergence | — |
| 4 | Lab 3: guards of `take` (fewer than 5) and `resolve` (resolution is written); effects of these transitions | the table only decides the next state; no operation checks these guards or sends these e-mails | absence | accept: `take` and `resolve` belong to UC5 and UC6, which are not built; the guards must be added with them |
| 5 | Lab 3: `after(3 days)` (BR-3) | the event `expire` exists, but no timer fires it | absence | accept for this slice: without the timer a Resolved ticket stays open and blocks a new ticket for the same equipment |
| 6 | Lab 3: sequence diagram, answers 400, 403, 409, 201 | the API also answers 404 for an unknown employee | divergence | accept: with sign-in the employee always exists, so the case is not part of the use case |
| 7 | Lab 3: sequence diagram of UC1 has only `POST /tickets` | the API also has `GET /tickets/{id}` | divergence | accept: it belongs to UC2 Track Ticket and is used here to check that data survives a restart |
| 8 | Lab 1: steps 1–2; Lab 4: container Web App | not built; `curl` and the tests play the employee | absence | accept: the first slice goes through the API; pages come next |
| 9 | Lab 1: precondition "the employee is signed in" | no sign-in, `employeeId` comes in the request | absence | accept for a study prototype only: today anybody can submit a ticket in another person's name |
| 10 | Lab 4: ADR-001, a job sends the e-mails; E-mail Service | the e-mails are stored in `outbox`; nothing sends them | absence | accept: the external system is simulated; `sent_at` stays empty |

**What the comparison showed.** The names, the tables and the state transitions agree with the models. The code adds two
answers that the sequence diagram does not show (rows 6 and 7). The Web App, sign-in, the timer, the e-mail job and the
rules of the other use cases are not built yet; each is a known limit of this slice.
