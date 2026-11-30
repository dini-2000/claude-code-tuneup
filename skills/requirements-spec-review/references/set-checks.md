# Set checks for a buyer-side review

The buyer should be able to answer each question from the document alone. A "no" in the first two sections is usually a tier 1 blocker.

## Can a bidder price it?

- **Scope.** What is in, out and deferred, and which phase or release each requirement belongs to. Fix: a phase column and an out-of-scope list.
- **Volumes.** Users by type, transactions, records, documents, sites, peak loads and yearly growth. Without them each bidder prices a different system. Fix: a volumes table with today's figures and the design horizon.
- **Placeholders.** Each TBD or blank turns into a risk premium or an assumption in every bid. Fix: fill them before issue, or state the assumption every bidder must price.
- **Mandatory share.** Count mandatory against desirable lines or codes. When nearly everything is mandatory, nothing is prioritised and few bidders can comply honestly. Say what a "not met" on a mandatory line does: disqualify the bid, cost it marks, or send it to clarification.
- **Response format.** Each line should take one answer in the compliance codes the response rules allow. Compound lines, desirable clauses inside mandatory lines, obligations that fit no code, and lines that contradict the response instructions all break scoring.

## Can the buyer accept against it?

- Each requirement has a way to verify it, and each NFR carries a number with a unit, a condition and a measuring point.
- Future-proofing lines that nobody can test at acceptance: make them measurable or move them out.
- Acceptance that waits on a third party (another vendor, a regulator, a partner outside the contract): say who carries the delay.
- Uptime or speed targets that depend on infrastructure the vendor does not run, such as the buyer's network, data centre or a shared platform: measure at the vendor's boundary, or exclude what the vendor does not control.

## Who owns each dependency?

- **Integrations.** For each external system: its owner, its status (live, being built, planned), who supplies the interface specification, the fallback if it is late, and whether acceptance waits on it.
- **Interfaces between vendors.** Who writes the shared specification, by when, and who settles disputes.
- **Regulated connections and approvals.** Payment networks, identity services, health data exchanges, licences: who holds the connection and who applies for each approval.
- **Data migration.** Source systems, data quality, who cleans the data, who signs off the migrated records, and the cut-over plan.
- **Record ownership.** Who owns the data during and after the contract, and how it is handed back at exit.
- **Shared deployments.** With several tenants or agencies on one platform: how each tenant's data is kept apart, and which records are shared on purpose.

## Is it consistent?

- With the sponsor's stated policy, strategy and law. Flag a conflict and name who decides; don't settle it in the review.
- Across chapters: duplicates (the script lists exact ones and ones with the same words), contradictions, figures that differ.
- Terms: each term of art defined once, in a glossary, and used one way throughout.

## What is missing?

- NFRs, each with a measure: performance, availability, security, privacy, accessibility, usability, scalability, backup and recovery, audit logging, support and maintenance.
- Roles and permissions, reporting, notifications and audit trails, where the service needs them.
- Transition and exit: training, documentation, warranty, support levels, knowledge transfer and hand-back.
- Open review comments: each needs a reply and a resolution before issue.

## Fix patterns

| Problem | Fix |
|---|---|
| No volumes | A volumes table: item, today, design horizon, peak, source |
| Everything mandatory | Keep mandatory for what would make the buyer reject a bid; move the rest to desirable, with marks |
| Untestable NFR | Number, unit, condition, measuring point and measurement period |
| Third-party dependency | Owner, status, date, fallback, and whether acceptance waits on it |
| Duplicate across chapters | Keep one and point to it from the other |
| Undefined term | A glossary entry with a measurable definition |
