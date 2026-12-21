# Lab 2 — Structure and data

## Class diagram (domain model)

```mermaid
classDiagram
    direction LR
    class Employee {
        name
        email
        department
    }
    class SupportEngineer {
        name
        email
    }
    class Category {
        name
    }
    class Equipment {
        inventoryNumber
        model
    }
    class Ticket {
        title
        description
        priority : TicketPriority
        createdAt
        resolution
        status : TicketStatus
    }
    class TicketStatus {
        <<enumeration>>
        New
        InProgress
        Resolved
        Closed
        Cancelled
    }
    class TicketPriority {
        <<enumeration>>
        Low
        Medium
        High
    }
    Employee "1" -- "0..*" Ticket : submits
    SupportEngineer "0..1" -- "0..*" Ticket : handles
    Ticket "0..*" -- "1" Category : belongs to
    Ticket "0..*" -- "0..1" Equipment : concerns
    Employee "0..1" -- "0..*" Equipment : uses
    SupportEngineer "1..*" -- "0..*" Category : specializes in
    Ticket ..> TicketStatus
    Ticket ..> TicketPriority
```

How to read it:

- An Employee submits any number of Tickets; a ticket is submitted by exactly one employee.
- A SupportEngineer handles any number of Tickets; a ticket is handled by at most one engineer (none while it is New).
- A Ticket belongs to exactly one Category; a category has any number of tickets.
- A Ticket concerns at most one piece of Equipment; equipment can appear in any number of tickets over time.
- An Employee uses any number of pieces of Equipment; a piece of equipment is used by at most one employee (none while it is in stock).
- A SupportEngineer specializes in any number of Categories; a category has at least one engineer.
- There is no composition, on purpose: a ticket stays in the history even when equipment is written off.

A rule that the diagram cannot show: for one piece of equipment there is at most one open ticket (New, InProgress or Resolved).

## ERD

```mermaid
erDiagram
    employees ||--o{ tickets : submits
    support_engineers |o--o{ tickets : handles
    tickets }o--|| categories : "belongs to"
    tickets }o--o| equipment : concerns
    employees |o--o{ equipment : uses
    support_engineers ||--o{ engineer_categories : "specializes in"
    categories ||--|{ engineer_categories : groups
    employees {
        integer id PK
        text name
        text email UK
        text department
    }
    support_engineers {
        integer id PK
        text name
        text email UK
    }
    categories {
        integer id PK
        text name UK
    }
    engineer_categories {
        integer engineer_id PK, FK
        integer category_id PK, FK
    }
    equipment {
        integer id PK
        integer employee_id FK
        text inventory_number UK
        text model
    }
    tickets {
        integer id PK
        integer employee_id FK
        integer engineer_id FK
        integer category_id FK
        integer equipment_id FK
        text title
        text description
        text priority
        text created_at
        text resolution
        text status
    }
    outbox {
        integer id PK
        text recipient
        text subject
        text created_at
        text sent_at
    }
```

`outbox` is a technical table for e-mails that wait to be sent (see ADR-001 of Lab 4); it has no class in the domain model.

## From the class diagram to the ERD

| In the class diagram | In the ERD | Rule used |
|---|---|---|
| class `Ticket` | table `tickets` | a class becomes a table; its name is plural and lower-case |
| `Employee "1" -- "0..*" Ticket` | `tickets.employee_id` FK, not null | one-to-many: the foreign key is on the "many" side |
| `SupportEngineer "0..1" -- "0..*" Ticket` | `tickets.engineer_id` FK, may be null | optional end: the foreign key may be empty |
| `Ticket "0..*" -- "1" Category` | `tickets.category_id` FK, not null | one-to-many |
| `Ticket "0..*" -- "0..1" Equipment` | `tickets.equipment_id` FK, may be null | optional end |
| `Employee "0..1" -- "0..*" Equipment` | `equipment.employee_id` FK, may be null | optional end |
| `SupportEngineer "1..*" -- "0..*" Category` | table `engineer_categories` | many-to-many: a join table with a two-column key |
| `TicketStatus`, `TicketPriority` | text columns `status`, `priority` | an enumeration becomes a text column with a fixed list of values |

**Rules that the keys cannot express — and where they will be enforced:**

- At most one open ticket per piece of equipment: a partial unique index in the database.
- A ticket in InProgress, Resolved or Closed has an engineer: a `CHECK` constraint in the database.
- The equipment of a ticket is used by the employee who submits it: in the code.
- A category has at least one engineer (`1..*`): in the code that manages the reference data (demo data for now).
