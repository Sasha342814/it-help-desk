# AI log

One short entry per lab — a few honest lines are enough. If you did not use AI in a lab, write one line instead: "Lab 2 — AI not used." Never give an AI tool passwords, keys or other people's personal data.

## Lab 1 — 2026-12-21

|                              |                                                                                                                                                                           |
| :--------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Tool**                     | Gemini                                                                                                                                                                    |
| **What I asked**             | Helped structure and review the initial `README.md`, PlantUML use case diagram, and main use case specification (`Submit Ticket`) for IT Help Desk.                       |
| **What I accepted**          | Kept 2 primary human actors (`Employee`, `Support Engineer`), 1 external system (`E-mail Service`), user-goal use cases (`UC1`–`UC5`), and extensions (`4a`, `4b`, `6a`). |
| **What I rejected, and why** | Rejected adding `Log in` as a separate use case and extra roles not needed for a small IT Help Desk.                                                                      |

## Lab 2 — 2026-12-21

|                              |                                                                                                                                                                            |
| :--------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Tool**                     | Gemini                                                                                                                                                                     |
| **What I asked**             | Helped build and review the domain class diagram, ERD, and mapping rules in `docs/2-structure/README.md`.                                                                  |
| **What I accepted**          | Domain classes (`Employee`, `SupportEngineer`, `Category`, `Ticket`, `TicketStatus`), `snake_case` tables in the ERD, and documenting business rules outside foreign keys. |
| **What I rejected, and why** | Kept plain associations instead of composition so ticket history is preserved even if a category is archived, and did not store derived attributes.                        |

## Lab 3 — 2026-12-21

|                              |                                                                                                                                                                    |
| :--------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Tool**                     | Gemini                                                                                                                                                             |
| **What I asked**             | Helped review and fix the sequence diagram, `Ticket` state machine, and state-event table in `docs/3-behavior/README.md`.                                          |
| **What I accepted**          | Sequence diagram for `Submit Ticket` with an `alt` fragment, `Ticket` state machine matching `TicketStatus`, and state-event findings for conflicting transitions. |
| **What I rejected, and why** | Rejected adding composite states and extra participants to keep the diagrams minimal and aligned with Lab 2.                                                       |

## Lab 4 — 2026-12-21

|                              |                                                                                                                                                                  |
| :--------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Tool**                     | Gemini                                                                                                                                                           |
| **What I asked**             | Helped review the Structurizr DSL C4 model, container table, and `ADR-001` in `docs/4-architecture/README.md`.                                                   |
| **What I accepted**          | Containers (`Web App`, `API`, `Database`), external `E-mail Service`, and `ADR-001` (transactional `outbox` for notifications), plus adding `outbox` to the ERD. |
| **What I rejected, and why** | Rejected adding a separate message broker container, because deploying and monitoring another container is unnecessary for a small IT Help Desk.                 |

## Lab 5 — 2026-12-21

|                              |                                                                                                                                                                                                                                            |
| :--------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Tool**                     | Gemini                                                                                                                                                                                                                                     |
| **What I asked**             | Reviewed my vertical slice implementation in `src/` and `tests/`, SQLite foreign key constraints, `Ticket` state machine, and consistency with Labs 1–4.                                                                                   |
| **What I accepted**          | Mapping `snake_case` DB columns to `camelCase` JSON keys, enabling `PRAGMA foreign_keys = ON`, keeping transitions in one table, unit testing allowed/rejected transitions, and filling the consistency table in `docs/5-build/README.md`. |
| **What I rejected, and why** | Rejected building a full HTML `Web App` and a background SMTP e-mail worker, keeping the implementation focused on the `Submit Ticket` API vertical slice and `outbox` simulation.                                                         |
