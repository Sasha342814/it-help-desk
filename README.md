# IT Help Desk

IT Help Desk — невелика система заявок на технічну підтримку в межах однієї організації. Співробітник повідомляє про
проблему з комп'ютером, програмою, мережею або доступом, а інженер підтримки бере заявку в роботу й розв'язує її.
Сьогодні це роблять дзвінками, у чаті та особисто в коридорі: частина звернень губиться, дві людини займаються однією
проблемою, а співробітник не знає, чи хтось узагалі її побачив.

|                              |                                                                           |
| ---------------------------- | ------------------------------------------------------------------------- |
| **Author**                   | Харук Олександр, ІПЗ-33                                                   |
| **Roles**                    | Employee, Support Engineer                                                |
| **Main use case**            | UC1 Submit Ticket                                                         |
| **Entity with a life cycle** | Ticket: New → InProgress → Resolved → Closed, або Cancelled               |
| **External system**          | E-mail Service (у коді імітується: листи зберігаються в таблиці `outbox`) |

## Labs

| Lab                    | What is in it                                                               | Page                                                 |
| ---------------------- | --------------------------------------------------------------------------- | ---------------------------------------------------- |
| 1 — Requirements       | use case diagram; the specification of UC1                                  | [docs/1-requirements](docs/1-requirements/README.md) |
| 2 — Structure and data | class diagram; ERD; how one maps to the other                               | [docs/2-structure](docs/2-structure/README.md)       |
| 3 — Behavior           | sequence diagram of UC1; state machine of Ticket with its state-event table | [docs/3-behavior](docs/3-behavior/README.md)         |
| 4 — Architecture       | C4 model: system context and container views; one decision record           | [docs/4-architecture](docs/4-architecture/README.md) |
| 5 — Build and check    | the code of UC1, and the code compared with the models                      | [docs/5-build](docs/5-build/README.md)               |

How AI was used: [docs/ai-log.md](docs/ai-log.md).

## Business rules

| #    | Rule                                                                                              |
| ---- | ------------------------------------------------------------------------------------------------- |
| BR-1 | Для однієї одиниці обладнання є не більше однієї відкритої заявки (New, InProgress або Resolved). |
| BR-2 | Інженер не може взяти нову заявку, якщо вже має 5 заявок у стані InProgress.                      |
| BR-3 | Заявка в стані Resolved без відповіді співробітника протягом 3 днів закривається автоматично.     |
| BR-4 | Співробітник може скасувати заявку, доки вона New або InProgress.                                 |
| BR-5 | Заявку можна відкрити повторно лише зі стану Resolved; стан Closed остаточний.                    |
| BR-6 | Співробітник може вказати в заявці лише обладнання, закріплене за ним.                            |
