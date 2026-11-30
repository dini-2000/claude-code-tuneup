# Criteria for single requirements

Use these tests in step 4. The lists overlap: IIBA's suits business readers, 29148's suits contracts and systems work, and the language faults are what most reviews find in practice. Sources are listed in SKILL.md.

## IIBA's nine criteria (BABOK v3)

| Criterion | Ask |
|---|---|
| Atomic | Does the line hold one idea, complete in itself? |
| Complete | Is anything left to the reader's imagination? |
| Consistent | Does it conflict with another requirement or with the business need? |
| Concise | Is there content that adds nothing? |
| Feasible | Can it be built with the technology at hand, within the agreed time, budget and risk? |
| Unambiguous | Could two readers disagree on whether a solution meets it? |
| Testable | Can someone show that it is met? |
| Prioritized | Is its importance ranked or agreed? |
| Understandable | Can the people who sign it follow it: short clear sentences, in their own terms? |

## ISO/IEC/IEEE 29148:2018, single requirements

The standard lists nine characteristics of a single requirement: necessary, appropriate, unambiguous, complete, singular, feasible, verifiable, correct and conforming. The ones IIBA's list does not already cover, as review questions:

- **Necessary**: would removing it leave a gap? If not, cut it.
- **Appropriate**: is it at the right level for this document (a business need in a BRD, a system behaviour in an SRS), without design the buyer has no reason to fix?
- **Singular**: does it state one capability or constraint, so it takes one compliance answer?
- **Verifiable**: can it be shown by test, demonstration, inspection or analysis, and is the method clear?
- **Correct**: does it state the real need, with the right figures and references?
- **Conforming**: does it follow the document's template, keyword convention and ID scheme?

The standard judges the set separately, for example for completeness and consistency, and [set-checks.md](set-checks.md) covers the set. INCOSE's Guide to Writing Requirements (v4, 2023) ties each writing rule to characteristics of single statements and of sets. It covers writing requirements, not eliciting them.

## Language faults

Femmer and colleagues turned 29148's language criteria into "requirement smells". The script counts each of these, and the tender faults in the second table, by category.

| Fault | Examples | Fix |
|---|---|---|
| Subjective language | user friendly, easy to use, cost effective, intuitive | A measure: a first-time user finishes the task in N steps; a cost ceiling |
| Ambiguous adverbs and adjectives | almost always, significant, minimal, quickly | A number with a unit and a condition |
| Loopholes | as far as possible, if possible, where practical | State it or drop it; if it is optional, make it a desirable line |
| Open-ended terms | sufficient accuracy, etc., and so on, such as | List the items or give the threshold |
| Superlatives | best, highest, fastest | The threshold that counts as good enough |
| Comparatives | better, faster, more exact | Compared with what, and by how much |
| Negative statements | shall not, must not | Say what happens instead; keep a prohibition that can be tested |
| Vague pronouns | it, this or they with no clear subject | Name the thing |
| Incomplete references | as per the standard, applicable laws, see above | Name the document, version and clause |

Tenders and contract annexes add their own:

| Fault | Examples | Fix |
|---|---|---|
| Undefined service terms | real time, near real time, high availability, 24/7 support, scalable, secure | Numbers: response time at a stated percentile and load; availability per month with the measuring point and exclusions; support hours and response times by severity |
| Future-proofing | shall support future technologies, any future standard | Name the growth figure or standard, or move it to a roadmap or change process |
| Absolutes | always, never, 100%, zero downtime, unlimited | A measurable limit and its scope |
| Compound lines | two shalls under one ID, and/or, a list of features under one ID | One ID per requirement |
| Desirable inside mandatory | shall do X and should ideally do Y | Split it; the desirable part gets its own ID and code |

## Rewriting with EARS

EARS (Mavin and colleagues, 2009) gives six patterns. Use one when a requirement lacks its trigger, state or condition, and leave sound lines alone.

| Pattern | Template |
|---|---|
| Ubiquitous | The \<system\> shall \<response\>. |
| Event-driven | When \<trigger\>, the \<system\> shall \<response\>. |
| State-driven | While \<state\>, the \<system\> shall \<response\>. |
| Optional feature | Where \<feature is included\>, the \<system\> shall \<response\>. |
| Unwanted behaviour | If \<trigger\>, then the \<system\> shall \<response\>. |
| Complex | While \<state\>, when \<trigger\>, the \<system\> shall \<response\>. |

Example: "The system shall send a reminder quickly" becomes "When a payment is 3 days overdue, the billing system shall email a reminder to the account holder within 1 hour."

## Obligation keywords

ISO house style uses shall for a requirement, should for a recommendation and may for a permission. The IEEE SA style manual keeps shall for mandatory requirements and deprecates will and must for them. Many organisations use must instead. Find the document's stated convention and hold the document to it. If it states none, report that, since bidders read will and should as weaker than shall.

## Attributes

Each requirement should carry, as far as the document's scheme allows, a unique ID, a priority or compliance code, its source or owner, and how it will be verified. A requirements table with no verification method leaves acceptance open to argument.
