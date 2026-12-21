# Lab 4 — Architecture

The model is one text file: [workspace.dsl](workspace.dsl) (Structurizr DSL). Both pictures below are **views of that
one model**, exported from it (Structurizr CLI, rendered with PlantUML).

## System context view

![System context view](context.svg)

## Container view

![Container view](containers.svg)

| Container | Technology | What it is responsible for |
|---|---|---|
| **Web App** | HTML, JavaScript | the pages that employees and support engineers see; no business rules |
| **API** | Python | every business rule: who may submit a ticket, the life cycle of a ticket, notifications |
| **Database** | SQLite | everything the system must remember, including the e-mails that wait to be sent |

## ADR-001 — E-mails are stored first and sent later

**Status:** accepted

**Context.** When an employee submits a ticket, the support engineers must be notified by e-mail (UC1, step 6). The
E-mail Service is an external system: it can be slow or down. Extension 6a says that the ticket is kept and the e-mail
is sent later. Employees often report a problem exactly when the mail or the network is what is broken.

**Decision.** The API does not call the E-mail Service while the employee waits. It writes the e-mails into the table
`outbox` in the same transaction as the ticket. A job inside the API sends the stored e-mails, marks each one as sent
and retries after a failure.

**Consequences.**

- ✓ A ticket is never lost or refused because of an e-mail problem.
- ✓ The employee gets an answer fast: it does not wait for another system.
- ✗ The engineers may receive the e-mail later.
- ✗ One more table and one more job to run and monitor; if the job stops, nobody is notified and nothing fails visibly.
- ✗ An e-mail can arrive twice if the job stops after sending it and before marking it as sent.

**Alternatives that were rejected.** Send the e-mail inside the request: simpler, but submitting a ticket would fail or
hang together with the E-mail Service. Send it from a background thread without storing it: the e-mail is lost if the
API stops. A message broker: reliable, but one more container to run for a small system.
