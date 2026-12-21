# AI log

## Lab 1 — 2026-12-21

|                              |                                                                                                                                                                                 |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Tool**                     | Claude                                                                                                                                                                          |
| **What I asked**             | Gave the lab handout and starter.zip and asked to do the labs for IT Help Desk. Claude wrote the first version; I had no own version.                                           |
| **What I accepted**          | README, use case diagram (2 human actors, E-mail Service, 6 use cases), specification of UC1 Submit Ticket. Checked by Claude: the diagram was rendered from the PlantUML code. |
| **What I rejected, and why** | Rejected closing a resolved ticket after 3 days, because an employee may be away longer. Changed it to 5 days.                                                                  |

## Lab 2 — 2026-12-21

|                              |                                                                                                                             |
| ---------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| **Tool**                     | Claude                                                                                                                      |
| **What I asked**             | Asked for the class diagram, ERD and mapping table. Claude wrote them.                                                      |
| **What I accepted**          | 5 domain classes, 2 enumerations, the ERD with `outbox`, the mapping table. Checked by Claude: both diagrams were rendered. |
| **What I rejected, and why** | Rejected the `department` attribute of Employee, because no use case needs it.                                              |

## Lab 3 — 2026-12-21

|                              |                                                                                                                              |
| ---------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| **Tool**                     | Claude                                                                                                                       |
| **What I asked**             | Asked for the sequence diagram, state machine and state-event table. Claude wrote them.                                      |
| **What I accepted**          | Sequence diagram of UC1, state machine of Ticket (5 states), findings F1–F3. Checked by Claude: both diagrams were rendered. |
| **What I rejected, and why** | Rejected the limit of 5 tickets in progress, because it is too many for one engineer. Changed it to 3.                       |

## Lab 4 — 2026-12-21

|                              |                                                                                                                                |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| **Tool**                     | Claude                                                                                                                         |
| **What I asked**             | Asked for the C4 model and one decision record. Claude wrote them.                                                             |
| **What I accepted**          | 3 containers, E-mail Service, ADR-001 (outbox). Checked by Claude: workspace.dsl was exported with Structurizr CLI.            |
| **What I rejected, and why** | Rejected the label "Sends requests to", because it does not say what for. Changed it to "Submits and manages tickets through". |

## Lab 5 — 2026-12-21

|                              |                                                                                                                        |
| ---------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| **Tool**                     | Claude                                                                                                                 |
| **What I asked**             | Asked for the code of UC1, the tests and the comparison with the models. Claude wrote them.                            |
| **What I accepted**          | The code, the tests, the comparison table. Checked by Claude: 6 tests passed; requests answered 201, 409 and 404.      |
| **What I rejected, and why** | Rejected leaving the 404 answer out of the sequence diagram, because the API really sends it. Added it to the diagram. |
