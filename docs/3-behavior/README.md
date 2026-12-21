# Lab 3 — Behavior

## Sequence diagram: UC1 Submit Ticket

```mermaid
sequenceDiagram
    actor Employee
    participant Web as Web App
    participant API
    participant DB as Database
    participant Mail as E-mail Service

    Note over Employee,Web: the form with categories and equipment is on the screen (steps 1–2)
    Employee->>Web: submit ticket(category, priority, equipment, title, description)
    Web->>API: POST /tickets
    API->>DB: read the employee, the category, the equipment and its open ticket
    DB-->>API: rows
    alt the data is missing or wrong (4a)
        API-->>Web: 400 Bad Request, with the reason
        Web-->>Employee: shows what to correct
    else the equipment is not the employee's (4b)
        API-->>Web: 403 Forbidden, with the reason
        Web-->>Employee: shows the reason
    else the equipment has an open ticket (4c)
        API-->>Web: 409 Conflict, with the existing ticket
        Web-->>Employee: shows the existing ticket
    else the ticket is allowed
        API->>DB: insert the ticket (New) and the e-mails for the engineers
        DB-->>API: saved
        API-->>Web: 201 Created, with the ticket
        Web-->>Employee: shows the ticket number and status
    end
    Note over API,Mail: later, outside this request
    API-)Mail: send "New ticket" to the support engineers
```

How it follows the use case:

| Use case | In the diagram |
|---|---|
| steps 1–2 | the note at the top (not drawn as messages) |
| steps 3–4 | `submit ticket`, `POST /tickets`, the read from the database |
| extension 4a | first branch of `alt`: 400 Bad Request |
| extension 4b | second branch: 403 Forbidden |
| extension 4c | third branch: 409 Conflict with the existing ticket |
| steps 5 and 7 | last branch: the insert, 201 Created |
| step 6, extension 6a | the e-mails are stored in the insert and sent later by the asynchronous message |

## State machine: Ticket

```mermaid
stateDiagram-v2
    direction LR
    [*] --> New : submit / notify engineers
    New --> InProgress : take [engineer has fewer than 5 in progress] / notify employee
    New --> Cancelled : cancel / notify engineers
    InProgress --> Resolved : resolve [resolution is written] / notify employee
    InProgress --> Cancelled : cancel / notify engineer
    Resolved --> Closed : confirm / notify engineer
    Resolved --> InProgress : reopen / notify engineer
    Resolved --> Closed : after(3 days) / notify employee
    Closed --> [*]
    Cancelled --> [*]
```

The states are the values of `TicketStatus` in the [class diagram](../2-structure/README.md).

## State-event table

`submit` creates the ticket, so it has no column.

| State \ Event | take | resolve | cancel | confirm | reopen | after(3 days) |
|---|---|---|---|---|---|---|
| **New** | → InProgress, if the engineer has fewer than 5; else reject | reject | → Cancelled | reject | reject | n/a |
| **InProgress** | reject (F1) | → Resolved, if a resolution is written; else reject | → Cancelled (F2) | reject | reject | n/a |
| **Resolved** | reject | reject | reject | → Closed | → InProgress (F3) | → Closed |
| **Closed** | reject | reject | reject | ignore | reject | n/a |
| **Cancelled** | reject | reject | ignore | reject | reject | n/a |

n/a: the 3-day timer runs only while the ticket is Resolved. A repeated `confirm` or `cancel` (a double click) is ignored.

## Findings

| # | Cell | What the table showed | Decision |
|---|---|---|---|
| **F1** | InProgress × take | Двоє інженерів можуть бачити ту саму заявку як New і взяти її майже одночасно. | Reject. Код перевіряє поточний стан у момент зміни, а не той, який бачив інженер. |
| **F2** | InProgress × cancel | Проблема може зникнути, коли інженер уже працює. Без скасування заявка займає одне з 5 місць інженера. | Дозволено: перехід InProgress → Cancelled є в діаграмі, інженер отримує лист. BR-4 це фіксує. |
| **F3** | Resolved × reopen | Повторно відкрита заявка повертається інженеру, який уже може мати 5 заявок у роботі. | Дозволено: ліміт BR-2 стосується лише події `take`, інакше співробітник не зміг би повернути нерозв'язану проблему. |

## Tests that follow from the model

| Test | Events | Expected | Covers |
|---|---|---|---|
| TC1 | submit, take, resolve, confirm | Closed | the main path |
| TC2 | submit, take, take | the second `take` is rejected | F1 |
| TC3 | submit, take, cancel | Cancelled | F2 |
| TC4 | submit, resolve | rejected, stays New | a "reject" cell |
