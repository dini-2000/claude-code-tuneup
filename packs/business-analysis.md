# Business analysis

Requirements, specifications and processes: 7 skills in 2 packs. `./setup.sh --pack=business-analysis` adds them all to the essentials, and each pack below can go on its own. [All packs](README.md)

## Requirements and specifications

`./setup.sh --pack=business-analysis/requirements` adds 4 skills: elicitation, BRDs and FRSs, technical specs and spec reviews. It also puts `requirements-elicitation` in Claude's skill list, so Claude can use it mid-task without a search.

| Skill | What it does |
|---|---|
| [`business-analyst-agent`](../skills/business-analyst-agent/SKILL.md) | A senior business analyst that writes BA deliverables: business, functional and product requirements documents (BRD, FRD or FRS, PRD, SRS), user stories with... |
| [`requirements-elicitation`](../skills/requirements-elicitation/SKILL.md) | Requirement gathering techniques, stakeholder analysis, user story patterns, and specification validation. |
| [`requirements-spec-review`](../skills/requirements-spec-review/SKILL.md) | Buyer-side review of a requirements document or specification before it is issued, signed off or attached to a contract: FRS, SRS, BRD, PRD, URS, terms of... |
| [`technical-spec-writer`](../skills/technical-spec-writer/SKILL.md) | Writes technical specifications that bridge requirements and implementation: screen designs, API designs, database designs, and sequence and state transition... |

## Processes and change

`./setup.sh --pack=business-analysis/process` adds 3 skills: process maps, operations and change management.

| Skill | What it does |
|---|---|
| [`business-operations-skills`](../skills/business-operations-skills/SKILL.md) | Use when running, diagnosing, or designing internal business operations — process documentation, vendor SLAs, capacity planning, internal comms, SOP/runbook... |
| [`change-management`](../skills/change-management/SKILL.md) | Framework for rolling out organizational changes without chaos. |
| [`process-mapper`](../skills/process-mapper/SKILL.md) | Use when a BizOps lead, COO, or process-improvement owner needs to document an end-to-end business process (procurement, employee onboarding, incident handoff... |
